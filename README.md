# Contoso ML Repository Structure Review

> **Synthetic training reconstruction** — this repository was prepared for screenshot demonstrations, not imported from the original Google Drive course archive. Do not represent its file inventory as the original supplied asset.

GitHub is shown as of August 2026; specific interface details may have shifted.

## Four-dimension repository structure check

| Traceability dimension | Status | Evidence |
|---|---|---|
| **1. Code** | ✅ Easy to find | Training source in [`src/`](src/) |
| **2. Model assets** | ❌ Problem | Model metadata split between [`model-card-root.md`](model-card-root.md) and [`experiments/model-v2-card.md`](experiments/model-v2-card.md) |
| **3. Workflow files** | ✅ Easy to find | GitHub Actions definition in [`.github/workflows/train.yml`](.github/workflows/train.yml) |
| **4. Environment configuration** | ❌ Problem | Environment YAML mixed with [`src/`](src/training-env.yml) and [`notebooks/`](notebooks/experiment-env.yml) |

**One-place test:** Can a reviewer locate each dimension in one obvious place?

### Highest-leverage gaps

- **Model assets:** No dedicated `models/` location for model-version metadata.
- **Environment configuration:** No dedicated `envs/` location for environment YAML.

### Recommended migration order

1. **Window 1:** Organize environment YAML in `envs/`, temporarily retain old paths.
2. **Window 2:** Consolidate model metadata in `models/`, temporarily retain old links.
3. **Window 3:** Update `.github/workflows/` references and retire old paths after checks pass.

The sequence is a **proposed plan**, not completed changes. The intentionally disorganized files remain in place for the exercise.

## Figure screenshot pages

- [Figure 38 — Four-dimension check](docs/figure-38-four-dimensions.md)
- [Figure 39 — Highest-leverage gaps](docs/figure-39-highest-leverage-gaps.md)
- [Figure 40 — Recommendations and migration paths](docs/figure-40-recommendations.md)
- [Figure 41 — Non-overlapping migration windows](docs/figure-41-sequencing.md)
