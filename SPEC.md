# Spotify to YouTube specification

**Archived; historical behavior.**

| Implemented behavior | Acceptance if reactivated |
|---|---|
| Read up to 50 playlist items per run, search YouTube and append the first available result. | Mock both APIs; verify correct destination and record failed matches without real playlist writes. |
| Resume using a numeric offset stored in `progress.json`. | Verify the next run resumes at the offset; attempts advance it even without an insertion. |

The offset is not bound to a playlist. Results are not reviewed individually and the workflow writes to a real playlist with OAuth. Matching accuracy is not guaranteed.
