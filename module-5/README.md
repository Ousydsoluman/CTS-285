# Module 5 · DataMan Answer Checker

This Flask application carries forward the Module 4 answer-checking slice. The learner answers `7 × 8` and can retry once after an incorrect answer.

## Run in Codespaces

From this directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m flask --app app run --host=0.0.0.0
```

Open forwarded port 5000. Enter `50` to advance to Try 2 without revealing the answer (AC-2), then `54` to reveal `56` and close the round (AC-3). Restart Flask for a fresh round.

`app.py` handles web requests and chooses the feedback to display using the result from `dataman/logic.py`. The answer-checking rules and in-memory store were carried forward from Module 4. The browser cookie identifies the round while attempts are held in `dataman/store.py` for the life of the Flask process.

See the [implementation finding](../ux/decisions/m5-implementation-finding.md) and the [Module 4 acceptance criteria](../dataman-m4/README.md#acceptance-criteria-and-traceability).

## Practice-set extension (AC-6)

From the answer checker, open **Manage the practice set**. The demo opens
with nine members. Add `10 x 3 = ?` to bring the set to ten. Select
`11 x 3 = ?` and try to add it. The page displays the limit message and
keeps the same ten members. Return to the answer checker and try `50`, then
`54` to confirm the original behavior. Restart Flask to reset the demo.

See the [feature decision and test evidence](../ux/decisions/m5-practice-set-extension.md).
