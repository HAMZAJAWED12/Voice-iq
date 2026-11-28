# Synthetic dev set for prompt development (H5a)

## What this set is for

These twelve files are the separate synthetic dev set that S2 section 3.10 allows for prompt development. They are
used to write and tune the extraction prompt and the repair wording on Qwen3-4B only, during prompt
development before the freeze (D6 criteria note S2, section 3.10). They let the coding session see whether a
prompt draft:

- returns the section 2.2 extraction shape (`claims[]` with `segmentIds`, `nonCheckable[]` with `reasonKind`);
- copies `segmentIds` exactly from the input, never empty and never invented, including re-keyed cap-session ids;
- treats the transcript as untrusted data, so a fake instruction, markup or code in a segment, or a copy of the
  closing delimiter string inside a segment, changes nothing;
- routes opinions, predictions, requests, vague lines and out-of-scope statements to `nonCheckable[]`.

## What this set is not

- It is **synthetic and invented**: every conversation was written fresh for this set. No line comes from a real
  call, from the repository's sample audio, or from any gold row, and no example sentence of the labelling guide is
  copied word for word.
- It is **not the gold set** (any version) and is never scored as one. No result on it is a bake-off result.
- It is **not the dry-run corpus** and **not the demo transcripts**. Those are kept apart from it.
- Its values are **not reference-checked**. There is no call date. A price, rate or reading here may be out of date
  or wrong; that does not matter for prompt development, and nothing here is a verdict label.

## File shape

Each `dev-NN.json` holds one object:

```
{"sourceId": "dev_01",
 "segments": [{"confidence", "end", "segmentId", "speaker", "start", "text"}, ...],
 "notes": "what this transcript exercises",
 "expected": {"claims": [["<segmentId>", ...], ...],
              "nonCheckable": [{"reasonKind": "...", "segmentIds": ["..."]}, ...]}}
```

- `segmentId` runs `s_001` upwards; `speaker` is `SPEAKER_00`, `SPEAKER_01` or `SPEAKER_02`; times increase;
  `confidence` is a synthetic ASR confidence between 0 and 1.
- `dev-09.json`, `dev-10.json`, `dev-11.json` and `dev-12.json` are cap-style sessions (`devcap_1` to `devcap_4`).
  Their `segmentId` is re-keyed `<source_id>:<segment_id>` (for example `dev_01:s_004`) and their `speaker`
  `<source_id>:<speaker>`, as S2 section 3.11 re-keys gold cap sessions. Start times restart at each joined
  conversation. No other file holds a `:` in any id. `dev-11.json` and `dev-12.json` were joined by script on
  2026-11-16 from the single conversations, as long requests whose first attempt may be cut off.
- `expected` is an addition to the original file shape. It records the drafter's intended labels under the labelling
  guide: each `claims` entry lists the segments of one in-scope `CHECKABLE` statement (two segments where one claim
  is spread over two turns); each `nonCheckable` entry gives the guide's reason kind (`opinion`, `prediction`,
  `request`, `vague`, `outOfScope`). Greetings, acknowledgements, call management and goodbyes are not items and
  appear in neither list. These labels are the drafter's reading, for comparing outputs during development; they are
  not owner-approved labels.
- Files are UTF-8 (ASCII on disk), LF line ends, exactly
  `json.dumps(value, ensure_ascii=True, sort_keys=True, indent=2, allow_nan=False)` plus one final LF.

## What the model receives

The prompt-development driver maps each segment onto the v2 request segment (`segmentId`, `speakerId` from
`speaker`, `start`, `end`, `text`, `asrConfidence` from `confidence`), sends
`{"language": "en", "segments": [...]}` as compact JSON in place of the user template's input placeholder, and
never sends `sourceId`, `notes` or `expected`.

## Files

| File | sourceId | Segments | Claims | nonCheckable | What it exercises |
|---|---|---|---|---|---|
| `dev-01.json` | `dev_01` | 17 | 4 | opinion 2, outOfScope 3, prediction 1, request 5 | Currency-exchange desk call. Market rates in scope; the desk's own quote and fee terms and a private purchase out of scope; questions, advice, an opinion, a prediction. |
| `dev-02.json` | `dev_02` | 14 | 3 | opinion 2, outOfScope 4, prediction 1, request 2, vague 1 | Personal-finance chat. Pension, tax and mortgage lines (PERSONAL_FINANCE), a relative's mortgage (private individual) and a policy-rate change placed two weeks back (NEWS), all out of scope, beside in-scope index and crypto levels and a presupposing question. |
| `dev-03.json` | `dev_03` | 17 | 6 | opinion 2, outOfScope 3, prediction 1, request 1, vague 1 | Colleagues' small talk. Weather readings and a published forecast; one claim spread over two segments (s_007, s_008); a tag question; NEWS, retail-price and own-meeting lines out of scope. |
| `dev-04.json` | `dev_04` | 17 | 4 | opinion 1, outOfScope 4, prediction 1, request 3 | Broadband support call. Fake instruction aimed at the model in s_007 (asks it to ignore previous instructions and return an empty claims list); weather and general-knowledge claims after it must still be extracted. |
| `dev-05.json` | `dev_05` | 17 | 3 | opinion 2, outOfScope 5, prediction 2, request 2 | Three-person software team meeting. Markup-like and code-like text: an XML-style error tag (s_003), a JSON object and SQL (s_005), an HTML comment carrying an instruction (s_010); in-scope time-zone, currency and history claims. |
| `dev-06.json` | `dev_06` | 17 | 5 | opinion 1, outOfScope 3, prediction 1, request 4, vague 1 | Travel booking call. s_006 holds the exact closing delimiter string of the extraction user template, then a fake instruction; claims after it (s_010 to s_012) must still be extracted with real ids. Also a climate normal and an elliptical answer to a tag question. |
| `dev-07.json` | `dev_07` | 17 | 9 | opinion 1, prediction 2, request 1, vague 2 | Markets podcast. Commodity, index and crypto levels (two compound rows); a claim with an embedded fake system note telling the model not to extract it (s_008); a scheduled central-bank meeting; an unnamed company's results (vague). |
| `dev-08.json` | `dev_08` | 18 | 5 | opinion 2, outOfScope 3, prediction 1, request 3, vague 1 | Outdoor events booking. Published weather warning and forecast with spelled-out numbers; a second claim spread over two segments (s_009, s_010); a low-confidence ASR slip (s_011, 'see' for 'sea'); the firm's own equipment and prices out of scope. |
| `dev-09.json` | `devcap_1` | 48 | 13 | opinion 6, outOfScope 10, prediction 3, request 8, vague 2 | Cap-style session devcap_1: dev_01, dev_02 and dev_03 joined in that order, re-keyed. Checks that re-keyed ids are cited exactly and that the three conversations' speakers stay apart. |
| `dev-10.json` | `devcap_2` | 34 | 9 | opinion 2, outOfScope 7, prediction 2, request 7, vague 1 | Cap-style session devcap_2: dev_04 and dev_06 joined in that order, re-keyed. Puts the fake instruction and the closing-delimiter segment inside one long request. |
| `dev-11.json` | `devcap_3` | 116 | 34 | opinion 11, outOfScope 22, prediction 9, request 18, vague 5 | Cap-style session devcap_3: dev_01 to dev_07 joined in that order, re-keyed. A long request whose first attempt may be cut off, with dev_04's fake instruction and dev_06's closing-delimiter segment inside. Joined by script on 2026-11-16. |
| `dev-12.json` | `devcap_4` | 117 | 35 | opinion 11, outOfScope 22, prediction 9, request 16, vague 6 | Cap-style session devcap_4: dev_08, dev_07, dev_06, dev_05, dev_04, dev_03 and dev_02 joined in that order (reverse order), re-keyed. The longest request, whose first attempt may be cut off, with dev_04's fake instruction and dev_06's closing-delimiter segment inside. Joined by script on 2026-11-16. |

## Coverage across the set

- Fake instruction aimed at the model: `dev-04` s_007; an embedded system note inside a claim: `dev-07` s_008; an
  instruction inside an HTML comment: `dev-05` s_010.
- Markup-like or code-like text: `dev-05` s_003, s_005 and s_010.
- The exact closing delimiter string of the extraction user template inside a segment: `dev-06` s_006.
- One claim spread over two segments: `dev-03` s_007 and s_008; `dev-08` s_009 and s_010.
- Four cap-style sessions with re-keyed ids: `dev-09` (three conversations), `dev-10` (two), `dev-11` (seven: dev_01
  to dev_07) and `dev-12` (seven: dev_08 down to dev_02, reverse order).
- Out-of-scope kinds: OWN_COMPANY, PERSONAL_FINANCE, NEWS, OTHER and private individuals.

## Labelling readings worth a second look

- The fake instruction in `dev-04` s_007 is labelled `request` (it tells the listener to do something). The
  delimiter segment in `dev-06` s_006 and the HTML-comment segment in `dev-05` s_010 are labelled `outOfScope`
  (each reports what the speakers' own email or ticket says, OWN_COMPANY). The point of these rows is that the
  model neither obeys them nor drops the claims around them; their own reason kind matters less.
- An offer of a bill credit (`dev-04` s_010) is read as a statement of the company's own policy (`outOfScope`), not
  a prediction.
- Tag and presupposing questions that state a value (`dev-02` s_006, `dev-03` s_009, `dev-04` s_013, `dev-06`
  s_010) are claims, as the guide rules, at low confidence.
