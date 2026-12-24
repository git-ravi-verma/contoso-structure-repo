# Figure 38 — Walking the four dimensions in a fixed order

**Repository:** [contoso-structure-repo](../)

| Review order | Traceability dimension | One obvious location? | Evidence |
|---|---|---|---|
| 1 | **Code** | ✅ Yes | `src/train.py` |
| 2 | **Model assets** | ❌ No | `model-card-root.md`, `experiments/model-v2-card.md` |
| 3 | **Workflow files** | ✅ Yes | `.github/workflows/train.yml` |
| 4 | **Environment configuration** | ❌ No | `src/training-env.yml`, `notebooks/experiment-env.yml` |

> **Annotated finding:** Exactly two traceability dimensions fail the one-place test: model assets and environment configuration.

**Screenshot guidance:** Capture the GitHub repository file browser with the four-item checklist in the README below the file list, or capture this rendered assessment as a side-by-side reference.

**Alt text:** A GitHub repository assessment showing the four traceability dimensions, with model assets and environment configuration flagged as structural problems.

**Caption:** Figure 38. Walking the four dimensions in a fixed order.

*Synthetic reconstruction, not the original course archive.*
