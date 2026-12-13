"""Standalone FastAPI entrypoint for the Insight Service.

Mounts the `/v1/insights`, `/v1/fact-check` and `/internal/v1/agent-brain`
routes plus the ops endpoints, so the container image does not need the
heavy audio-processing stack (torch, whisper, pyannote, librosa, soundfile, ...).

The full pipeline lives in `app.main`, which additionally wires
`/v1/process-audio`. Use that entrypoint when you also need ASR /
diarization; there is no container image for it yet.

Run locally:
    uvicorn app.insight_main:app --reload --port 8888

Run in Docker (this is what the bundled Dockerfile invokes):
    uvicorn app.insight_main:app --host 0.0.0.0 --port 8888
"""

from contextlib import asynccontextmanager

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover - optional dep

    def load_dotenv(*_args, **_kwargs):  # type: ignore[no-redef]
        return False


from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app.agent_brain.api.agent_routes import router as agent_brain_router
from app.insights.api import router as insight_router
from app.insights.config.settings import get_settings
from app.insights.repository.db import init_db
from app.security.request_guard import RequestGuardMiddleware, guarded_limits
from app.utils.logger import configure_logging
from app.utils.readiness import database_ready, readiness
from app.utils.retention import run_retention

load_dotenv()

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    configure_logging(settings)
    init_db(settings)
    # Purges expired stored records; the job-directory purge is a no-op
    # unless job dirs exist (this image doesn't process audio), but kept for
    # parity with app.main when both share a data/ volume.
    async with run_retention():
        yield


# Interactive docs expose the full request/response schema of every route.
# Useful in dev, needless attack-surface detail in production.
_docs_enabled = settings.environment != "production"

app = FastAPI(
    docs_url="/docs" if _docs_enabled else None,
    redoc_url="/redoc" if _docs_enabled else None,
    openapi_url="/openapi.json" if _docs_enabled else None,
    title=f"{settings.service_name} — Insight Service",
    description=(
        "Standalone Insight Service surface. Exposes the conversational "
        "intelligence layer (sentiment, escalation, inconsistency, "
        "timeline, summaries) on top of pre-processed pipeline output. "
        "ASR / diarization / alignment are NOT included in this image — "
        "use `app.main` for the full pipeline."
    ),
    version=settings.service_version,
    lifespan=lifespan,
)

app.include_router(insight_router, prefix="/v1")
# Agent Brain carries its own /internal/v1/agent-brain prefix. It is
# pure-python (no ML deps), so the lightweight image serves it too — the
# Java Action Layer can call this image directly.
app.include_router(agent_brain_router)
# Checks the API key and declared size of guarded POSTs before the body is
# read, and counts the bytes that arrive (app/security/request_guard.py).
app.add_middleware(RequestGuardMiddleware, limits=guarded_limits(settings))


@app.get("/healthz", tags=["Ops"], summary="Liveness probe")
def healthz() -> dict:
    return {"status": "ok"}


@app.get("/readyz", tags=["Ops"], summary="Readiness probe: database reachable")
def readyz() -> JSONResponse:
    return readiness({"database": database_ready})


@app.get("/version", tags=["Ops"], summary="Service version + environment")
def version() -> dict:
    return {
        "version": app.version,
        "service": settings.service_name,
        "environment": settings.environment,
    }
