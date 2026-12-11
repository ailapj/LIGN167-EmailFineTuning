# Human-written bullets (RQ3)

Does the model still work when the bullets come from a person instead of from t5-base? This folder has the 40 human-written bullet sets and the comparison, made by `04_human_bullets_run.ipynb`.

## The test set
`human_bullets_sheet.xlsx`: 40 emails picked at random (seed 167) from the 500 eval emails, excluding the 50 used in the human evaluation and emails under 30 or over 250 words (median length 68 words). For each email, one team member wrote the 2–4 bullets they would jot down before writing it (`bullet_1`–`bullet_4`), in their own words, without looking at the T5 bullets, and skipping greetings and sign-offs. `writer` holds their initials; `id` links each row to the test set.

To rerun notebook 04, save the sheet as `human_bullets_sheet.csv` (or point `HB_CSV` at it).

## Outputs
- `bullet_extractiveness.csv`: how much of each bullet set is copied from the email. Human bullets copy 27% of their word 5-grams verbatim; T5 bullets copy 84%. Human bullets are also longer (median 34 words vs 26) and more numerous (3.0 per email vs 2.05).
- `generations_human_vs_t5_bullets.jsonl`: every system's output from both bullet sets (id, system, bullet_source, bullets, prediction, reference).
- `human_bullets_summary.csv`: mean ROUGE-L, BERTScore, bullet recall and output length per system and bullet source (Table 4 of the paper).
- `human_bullets_bootstrap.csv`: paired bootstraps over the 40 emails: each system with human vs T5 bullets, and each fine-tuned model vs bullets-only within each bullet source.

## Result
With human bullets, the fine-tuned models score within 0.025 ROUGE-L and 0.01 BERTScore of their scores with T5 bullets, while bullets-only loses 0.053 BERTScore. With only 40 emails the confidence intervals are wide, so read this as "no measurable drop", not as proof that there is none.
