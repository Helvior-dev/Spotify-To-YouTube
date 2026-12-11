# Plan

| Order | Task | Depends on | Verification |
|---|---|---|---|
| 1 | Document archival state and side effects. | — | Compare `SPEC.md` with `main.py` and README. |
| 2 | If reactivated, verify matching and offset with fake clients. | Explicit approval | Test pagination, first-match insertion and failed matches offline. |
| 3 | Optionally test on a dedicated empty playlist. | 2, consent | Compare inserted IDs with a short permitted list; preserve existing playlists. |

Independent: documentation does not depend on reactivation. No implementation is scheduled.
