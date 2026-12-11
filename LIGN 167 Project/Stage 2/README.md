# Stage 1 and stage 2: bullets → email

Despite the folder name, this holds both stages: picking the summarizer that writes the bullets (stage 1) and fine-tuning the model that writes emails from them (stage 2). All runs were done on a local GPU with t5-base in bf16. Everything here comes from notebooks 01–03.

To rerun, point `PROJECT_DIR` at a folder laid out as described in the top-level README (it needs `Project Files & Data/aeslc_dataset_dict`, plus `bullets/` and `stage2_runs/` for notebook 03).

## notebooks/
- `01_stage1_comparison.ipynb`: compares t5-base and flan-t5-base as the stage-1 summarizer on 30 random train emails. **Decision: t5-base.** flan-t5-base returned a single bullet for 23 of 30 emails, mostly one-line labels that look like subject lines (t5-base: 8 of 30).
- `02_generate_bullets.ipynb`: data fixes (exact and near-duplicate removal, including val/test emails that are near-copies of train emails; a 512-token filter), t5-base bullets for every split, and a cleanup of invented attributions in the bullets. Counts are in `bullets_t5_cleaned/cleaning_log.json`.
- `03_stage2_train_eval.ipynb`: fine-tunes the three variants (ordered / shuffle / shuffle_drop), runs the baselines and metrics, builds the human-eval sheet, and runs the paired bootstrap (last cell). Its results are in `../Evaluation/`. To run only the bootstrap on saved models: `SKIP_TRAIN=1 RUN_BASELINES=0 RUN_OVERFIT_CHECK=0`.
- `03_smoke.ipynb`: a tiny end-to-end test run (`SMOKE=1`). It only shows the pipeline works; its numbers mean nothing.

## stage1_comparison/
Notebook 01's outputs: `stage1_stats.csv` (the comparison table), `stage1_outputs.jsonl` (all bullets from both models), and a blind rating sheet with its key. The decision was made from the stats and examples; no filled-in rating sheet is in the repo.

## bullets_t5_cleaned/
The training data: `train.jsonl.gz` (run `gunzip` before rerunning 03), `val.jsonl`, `test.jsonl` with 12,624 / 1,704 / 1,656 emails. Fields: id, split, source, subject, email, bullets, bullet_model, n_tokens. `cleaning_log.json` has every count from notebook 02.

These are not the same data as `t5_synthetic_bullets/` in the parent folder, which holds the 30 emails from the first stage-1 attempt.

## stage2_runs/
- `training_logs/trainer_state_*.json`: loss curves. Validation loss was lowest at epoch 4 for all three variants (ordered: 2.372), and that checkpoint was kept.

Model weights (about 0.9 GB per variant) are not uploaded. Rerunning notebook 03 recreates them.

## Evaluation
Results, generations, the bootstrap and the human evaluation are in `LIGN 167 Project/Evaluation`. Its README has the results tables.
