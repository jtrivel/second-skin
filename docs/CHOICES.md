# Choice ledger

Proposed variables for Chapter 1. None are implemented. Use Ren’Py default declarations and store decisions per save.

| ID | Variable | Initial | Possible values | Future use |
| --- | --- | --- | --- | --- |
| 01A | studio_role | None | self, camera, exit | Who was present for the photo? |
| 01B | print_fate | None | private, shown, shredded, mara, absent | Can the album contain the portrait? |
| 01C | call_reply | None | full, pay, deflect | What can the friend mention on Saturday? |

## Continuity rules

- self permits private, shown or shredded. Only shown means Mara saw the finished self-portrait. She knows about the lighting test in each case.
- camera implies mara. Only Mara keeps her prints. exit implies absent. There is no photo in that branch.
- full tells the friend what happened on that path. pay reveals the raise alone. deflect shares nothing about the shift. No call transfers an image.
- A later album needs a surviving print and a player choice to include it. Resolve any later disposal before displaying it.

For each new decision add the source scene, allowed values, immediate effect, who knows, promised callback and the scene that finally pays it off.
