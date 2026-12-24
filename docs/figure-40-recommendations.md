# Figure 40 — Structure recommendations with migration notes

Each proposed change includes its **current pattern**, **proposed change**, and **low-disruption migration path**.

### Recommendation 1 — Consolidate environment files

**Current pattern:** `src/training-env.yml` and `notebooks/experiment-env.yml` sit beside source code and notebook materials.

**Proposed change:** Place environment definitions under `envs/`, with separate `train.yml` and `experiment.yml` files.

**Migration path:** In Window 1, add copies under `envs/` without deleting the old files. Keep existing jobs running until the references are updated and validated.

### Recommendation 2 — Consolidate model metadata

**Current pattern:** Model cards are split between `model-card-root.md` and `experiments/model-v2-card.md`.

**Proposed change:** Store model-version metadata together under `models/` with named version manifests. Keep model binaries outside Git.

**Migration path:** In Window 2, add consolidated metadata, provide links from old locations, and remove old copies only after consumers confirm the new paths.

### Recommendation 3 — Retire obsolete workflow paths

**Current pattern:** `.github/workflows/train.yml` points to the existing environment file under `src/`; this is acceptable now but will become obsolete after Recommendation 1.

**Proposed change:** Update the workflow's environment path to `envs/train.yml`.

**Migration path:** In Window 3, change and validate workflow references, then remove the legacy environment YAML after confirming no remaining consumers.

> The third recommendation is **a dependent migration task**, not evidence of a third failed traceability dimension.

**Alt text:** Three structure recommendations, each showing current pattern, proposed change, and low-disruption migration path.

**Caption:** Figure 40. Each recommendation written with its migration note.

*Synthetic reconstruction, not the original course archive.*
