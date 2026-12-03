# Module 5 decision · Practice-set capacity

## Question and acceptance criterion

Can a user add a problem through Flask while preserving the practice-set limit
from [Module 4 AC-6](../../dataman-m4/README.md#acceptance-criteria-and-traceability)?
Adding the tenth problem must succeed. Adding an eleventh must be rejected with
the same ten problems still in the set.

## Implementation and decision

The form on `/practice-set` sends a catalog ID. Flask calls the existing
`AnswerChecker.add_problem_to_set` rule, then redirects to show the resulting
membership and feedback. The checker owns the limit and duplicate rule, and
`MemoryStore` owns the catalog and membership. The demo starts with nine
members so the boundary can be exercised directly. The editable practice set
has its own membership so editing it does not change the original single-problem
learner demo.

## Test results and evaluation

| Evidence | Observed with the Flask test client |
| --- | --- |
| AC-6, add the tenth problem | Starting from nine, adding `10 x 3` displayed “Problem added” and ten members. |
| AC-6, reject the eleventh | Adding `11 x 3` displayed the limit error. The count and ordered list matched the previous response. |
| Feature input checks | A duplicate and an unknown catalog ID each produced feedback. The next valid addition still brought the nine-member set to ten. |
| Change impact, AC-2 and AC-3 | Submitting `50` on the learner page advanced to Try 2 without revealing the answer. After editing the practice set, `54` revealed `56` and completed the round with two recorded attempts. |
| Change impact, AC-1 | A fresh learner round accepted `56` on the first try and recorded one attempt. |

## Revision and next question

Keep capacity validation in the reusable checker and display its response in
Flask. The demonstrated changes last for the lifetime of the app process.
Before persisting set edits, determine how authorized editors will be identified
and how storage will enforce the limit when two editors add a problem at once.
