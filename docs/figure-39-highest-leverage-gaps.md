# Figure 39 — Highest-leverage gap for each failing dimension

| Problem dimension | Current paths | Single highest-leverage gap | Target |
|---|---|---|---|
| ❌ **Model assets** | `model-card-root.md` and `experiments/model-v2-card.md` | Model-version metadata has no single discoverable home. | `models/` |
| ❌ **Environment configuration** | `src/training-env.yml` and `notebooks/experiment-env.yml` | Environment definitions are mixed with code and notebooks. | `envs/` |

**Keep the audit targeted:** Code already has a clear `src/` location, and GitHub Actions files already live in `.github/workflows/`. Do not call these dimensions broken merely to increase the recommendation count.

**Alt text:** Two failed traceability dimensions annotated with their highest-leverage gaps: scattered model metadata and environment YAML outside a dedicated envs directory.

**Caption:** Figure 39. The highest-leverage gap named for each failing dimension.

*Synthetic reconstruction, not the original course archive.*
