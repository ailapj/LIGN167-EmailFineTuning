# Stage 2: bullets → email (Terri)

All runs were done on a local GPU with t5-base, in bf16. Everything here comes from notebooks 01–03.
To rerun on Colab, point `PROJECT_DIR` at a folder that contains `Project Files & Data/aeslc_dataset_dict`.

## notebooks/
- `01_stage1_comparison.ipynb`: compares t5-base and flan-t5-base as the stage-1 summarizer on 30 random train emails. The saved outputs show the stats and examples. **Decision: t5-base.** Flan mostly outputs one-line labels that look like subject lines (23/30 single-bullet).
- `02_generate_bullets.ipynb`: data fixes (exact and near-duplicate removal, including val/test emails that are near-copies of train emails; a 512-token filter) and t5 bullets for every split. Also cleans up invented attributions in the bullets. See `bullets/cleaning_log.json`.
- `03_stage2_train_eval.ipynb`: fine-tunes 3 variants (ordered / shuffle / shuffle_drop), runs the baselines and metrics, and builds the human-eval sheet (outputs saved to `Evaluation/`). The paired bootstrap cell is at the end. Run it with `SKIP_TRAIN=1 RUN_BASELINES=0 RUN_OVERFIT_CHECK=0`.
- `03_smoke.ipynb`: a tiny end-to-end test run (`SMOKE=1`). It's here only to show the pipeline works; its numbers mean nothing.

## stage1_comparison/
Stats, all outputs, and a blind rating sheet plus its key. **Raters: don't open `stage1_blind_key.csv`.**

## bullets_t5_cleaned/
`train.jsonl.gz` (gzipped; run `gunzip` before rerunning 03), `val.jsonl`, `test.jsonl` (12,624 / 1,704 / 1,656 emails). Fields: id, split, source, subject, email, bullets, bullet_model, n_tokens.
These are not the same data as `t5_synthetic_bullets/` in the parent folder: these went through the duplicate and length filtering and the attribution cleanup described in `cleaning_log.json`.

## stage2_runs/
- `training_logs/trainer_state_*.json`: loss curves. Best checkpoint at epoch 4 for all three variants.

Model weights (about 0.9 GB per variant) are not uploaded. They're on Terri's machine under `stage2_runs/*/best/`.

## Evaluation
Results, generations, the bootstrap and the human-eval sheet are in the **Evaluation** folder next to this one (`LIGN 167 Project/Evaluation`). Its README has the results tables.
