# Figure 41 — Sequence three migrations without collisions

| Migration window | Proposed migration | Files or folders touched | Finish condition |
|---|---|---|---|
| **Window 1** | Add centralized environment definitions | `envs/`, `src/training-env.yml`, `notebooks/experiment-env.yml` | Both new environment YAMLs exist; old paths still work |
| **Window 2** | Consolidate model-version metadata | `models/`, `model-card-root.md`, `experiments/model-v2-card.md` | New metadata links resolve; old cards remain discoverable |
| **Window 3** | Update workflow references and retire legacy environment paths | `.github/workflows/train.yml`; later remove old YAMLs | Workflow path verified; legacy files removed only after validation |

**Dependency:** Window 3 starts after Window 1; Window 2 is isolated and can be scheduled independently.

**Noncollision rule:** No two migrations run in the same window, and each window has an explicit set of paths. The same environment files may be *revisited later*, but not changed by simultaneous migrations.

**Alt text:** Three planned migration windows listing the folders they touch, with environment consolidation first, model metadata consolidation second, and workflow reference updates third.

**Caption:** Figure 41. The three migrations sequenced so none collide on the same paths.

*These migrations are proposed, not executed. The original structural issues remain visible for screenshots.*
