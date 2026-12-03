# Module 5 implementation finding

## Evidence

The Flask test client exercised the same two-miss path documented in the [Module 4 prototype](../../dataman-m4/docs/design/prototype-validation.md).

| Request | Observed behavior |
| --- | --- |
| Open the initial page | Try 1 of 2 |
| Submit 50 | One more try, with the answer hidden (AC-2) |
| Resend the first-attempt form | Still on Try 2, with the answer hidden |
| Submit 54 on Try 2 | Revealed 56, removed the form, and showed two recorded attempts (AC-3) |
| Submit again after the round closed | The final count remained two |

The Flask checks also passed for a correct first answer, a correct second answer, and invalid input followed by a correct first answer. A fresh application instance returned to Try 1.

## Finding

The Module 4 rule worked across separate HTTP requests when the browser continued to refer to the same server-side round. Replaying the first form demonstrated that the web interface needs to identify which try a submission belongs to. The route checks that identifier against the current state before calling the rule. Keep the attempt count and reveal decision in the reusable checker.

The memory store lasts only while the app runs. Restoring Try 2 after a restart would require saving the round's current position and attempt records together in persistent storage.
