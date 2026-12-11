# Evaluation: bullets → email (stage 2)

Everything here comes from `Stage 2/notebooks/03_stage2_train_eval.ipynb` (automatic metrics, generations, human-eval sheet) and `human_bullets/04_human_bullets_run.ipynb`. Automatic metrics use 500 test emails; perplexity uses the whole test set of 1,656.

## automatic_metrics/
- `results.csv` / `results.jsonl`: one row per system. Metrics: ROUGE-L, BERTScore (rescaled), test perplexity, bullet recall, re-summarization coverage, and order invariance.
- `bootstrap.csv`: paired bootstrap, 10k resamples over the 500 eval emails, for ROUGE-L, BERTScore and bullet recall, plus order invariance over 200 bullet sets (each regenerated in 5 orders with the saved `best/` models).
- `03_bootstrap_run.ipynb`: the run that produced `bootstrap.csv` (03 with `SKIP_TRAIN=1`; the output is in the last cell).

## human_bullets/
40 test emails with bullets written by the team, and the comparison with T5 bullets on the same emails. See its README.

## generations/
`generations_<system>.jsonl`: each system's outputs on the 500 eval emails (id, bullets, reference, prediction). The systems are bullets-only, zero-shot t5, zero-shot flan, and the ordered / shuffle / shuffle_drop fine-tunes.

## human_eval/
- `human_eval_sheet.csv.xlsx`: the completed ratings. 50 test emails × 6 systems, one row per (email, slot), with system order shuffled per email. Raters filled in columns E–H using these instructions:
  - **fluency_1to5**: does it read like a natural email (writing quality only).
  - **faithful_1to5**: is everything supported by the bullets. Generic filler ("Let me know if you have any questions", "Thanks,") doesn't count against it.
  - **hallucination_yes_no**: "yes" if the output states any specific fact not in the bullets (a name, date, number, attachment or commitment).
  - **rater**: the rater's initials on every row.
  - Outputs that are just "True" or "False" are zero-shot t5 failing the task: rate them fluency 1, faithful 1, hallucination "no".
- `human_eval_key.csv`: maps (id, slot) to system.
- `human_eval_rated_with_systems.csv`: every rating joined to its system (unblinded).
- `human_eval_summary.csv`: mean per system with a 95% bootstrap CI over emails.
- `human_eval_bootstrap.csv`: paired bootstrap comparisons (10k resamples over emails).
- Rated by TT, LM and AJ (172 / 79 / 49 rows). No email was rated twice, so there's no inter-rater agreement.
- Caveat: the ratings are blind only for the fine-tuned models. Bullets-only and zero-shot t5 are easy to recognize.

## Headline results

Order-invariance values here come from the first evaluation run (`results.csv`). The bootstrap in `bootstrap.csv` regenerated those outputs from the saved models and got 0.602 for ordered; the paper reports the bootstrap values.

| run | ROUGE-L | BERTScore | PPL | order pairwise ROUGE-L |
|---|---|---|---|---|
| bullets only | 0.494 | 0.427 | – | – |
| zero-shot flan | 0.335 | 0.273 | – | – |
| ordered | 0.481 | 0.416 | 10.25 | 0.604 |
| shuffle | 0.472 | 0.418 | 10.25 | 0.725 |
| shuffle_drop | 0.477 | 0.419 | 10.21 | 0.728 |

- On both ROUGE-L and BERTScore, all three fine-tuned models score below copying the bullets (significant by the paired bootstrap: about −0.01 to −0.02 ROUGE-L and −0.008 to −0.011 BERTScore). All of them beat zero-shot flan by about +0.14 on both metrics. The models mostly repeat the bullets and add stock sign-offs. Median length: 32 words for predictions, 25 for the bullets, 67 for the real emails.
- Shuffle augmentation makes the output much less sensitive to bullet order: pairwise ROUGE-L across orders goes from 0.60 to 0.73 (+0.12, 95% CI [0.11, 0.14]), and the spread against the reference drops by about 30%. The cost is about 0.01 ROUGE-L for shuffle (significant) and 0.005 for shuffle_drop (not significant). BERTScore and bullet recall don't differ significantly between the variants. Perplexity is about the same (10.21–10.25), but it wasn't bootstrapped.

## Human evaluation (50 emails, mean [95% CI])
| system | fluency (1–5) | faithful (1–5) | hallucination rate |
|---|---|---|---|
| bullets only | 3.36 [3.16, 3.56] | 4.98 [4.94, 5.00] | 2% [0, 6] |
| zero-shot t5 | 1.34 [1.16, 1.54] | 1.70 [1.36, 2.10] | 4% [0, 10] |
| zero-shot flan | 3.58 [3.32, 3.82] | 3.72 [3.40, 4.02] | 44% [30, 58] |
| ordered | 3.84 [3.68, 4.00] | 4.20 [3.94, 4.46] | 40% [26, 54] |
| shuffle | 3.80 [3.60, 3.98] | 4.32 [4.06, 4.56] | 30% [18, 42] |
| shuffle_drop | 3.80 [3.62, 3.98] | 4.18 [3.90, 4.44] | 38% [24, 52] |

- **Fluency vs. faithfulness trade-off.** The fine-tuned models are more fluent than bullets-only (+0.44 to +0.48, p < 0.001), but less faithful (−0.66 to −0.80) and much more likely to hallucinate (30–40% vs. 2%, p < 0.001). The ordered model beats zero-shot flan on fluency (+0.26, p = 0.04) and faithfulness (+0.48, p = 0.01); their hallucination rates are about the same.
- **Where the hallucinations come from.** The most common one is an invented "Attached is…" (21 of the 54 hallucinated fine-tuned outputs). On the full test set the fine-tuned models write an unsupported "attach" in about 15% of emails, close to the 16.8% of real emails that mention one. Invented greetings with names come next. The bullets leave out details the real emails contain, so the model learns to fill them in with typical email content.
- **The variants don't differ on any human measure.** Shuffle has the lowest hallucination rate, but the difference from ordered isn't significant (−0.10, p = 0.12). Augmentation buys order robustness at no human-rated cost.
- **Robustness check.** Raters differ in strictness (mean fluency from 2.96 to 3.78), and 16 emails were split across raters. The same pattern holds on only the 34 single-rater emails, and after subtracting each rater's mean.
- **Caveats.** 50 emails; the raters are project authors; blind only for the fine-tuned models (bullets-only and zero-shot t5 are recognizable); no inter-rater agreement.
