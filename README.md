# LIGN 167 Final Project: Writing Emails from Bullet Points

Can a small encoder-decoder model learn to turn a few bullet points into a full email when no dataset pairs emails with their authors' notes? We build synthetic training pairs by summarizing Enron emails (AESLC) into bullets with t5-base, then fine-tune t5-base (220M parameters) to recover each email from its bullets.

The paper is [`LIGN 167 Project/Final Project Paper.docx`](LIGN%20167%20Project/Final%20Project%20Paper.docx).

## Results at a glance

500 test emails for the automatic metrics; human ratings on 50 of them.

| System | ROUGE-L | BERTScore | Fluency (1–5) | Hallucination |
|---|---|---|---|---|
| Bullets-only (bullets joined) | 0.494 | 0.427 | 3.36 | 2% |
| Zero-shot flan-t5-base | 0.335 | 0.273 | 3.58 | 44% |
| Fine-tuned, ordered | 0.481 | 0.416 | 3.84 | 40% |
| Fine-tuned, shuffle | 0.472 | 0.418 | 3.80 | 30% |
| Fine-tuned, shuffle + drop | 0.477 | 0.419 | 3.80 | 38% |

- The fine-tuned models write more fluent emails than the bullets alone and cover almost every bullet, but they don't beat the bullets on ROUGE-L or BERTScore. More than 80% of the bullets' text is copied from the email, so the bullets already match the reference closely.
- 30–40% of fine-tuned outputs state a fact the bullets don't contain, most often an invented attachment.
- Training with shuffled bullets makes outputs much less sensitive to bullet order (pairwise ROUGE-L across orders 0.60 → 0.73) at a cost of 0.009 ROUGE-L.
- With 40 sets of human-written bullets, the fine-tuned models show no measurable drop.

## Pipeline

```
AESLC emails ──► [01] pick the summarizer ──► [02] clean data + make bullets ──► [03] fine-tune + evaluate ──► [04] human-bullet test
                 (t5-base vs flan-t5-base)    (12,624 / 1,704 / 1,656 emails)    (3 variants, 3 baselines)     (40 emails)
```

| Step | Notebook | What it does | Main outputs |
|---|---|---|---|
| 1 | `Stage 2/notebooks/01_stage1_comparison.ipynb` | Compares t5-base and flan-t5-base as the bullet writer on 30 random train emails. Picks t5-base. | `Stage 2/stage1_comparison/` |
| 2 | `Stage 2/notebooks/02_generate_bullets.ipynb` | Removes duplicates, near-duplicates and long emails; writes t5-base bullets for every email; strips invented attributions. | `Stage 2/bullets_t5_cleaned/` |
| 3 | `Stage 2/notebooks/03_stage2_train_eval.ipynb` | Fine-tunes the ordered, shuffle and shuffle + drop variants; runs the baselines and all automatic metrics; builds the human-eval sheet; paired bootstrap. | `Stage 2/stage2_runs/`, `Evaluation/automatic_metrics/`, `Evaluation/generations/`, `Evaluation/human_eval/` |
| 4 | `Evaluation/human_bullets/04_human_bullets_run.ipynb` | Runs every system on human-written and T5 bullets for the same 40 test emails and compares them. | `Evaluation/human_bullets/` |

Two more notebooks are saved runs of notebook 3: `Evaluation/automatic_metrics/03_bootstrap_run.ipynb` (the bootstrap only, reusing the trained models) and `Stage 2/notebooks/03_smoke.ipynb` (a tiny end-to-end test whose numbers mean nothing).

## Repository map

```
LIGN 167 Project/
├── Final Project Paper.docx
├── Project Files & Data/
│   ├── aeslc_dataset_dict/            AESLC train/validation/test after the first cleaning pass (Hugging Face DatasetDict)
│   └── lign167_aeslc_project.py       script that made it: removes one-word sign-off lines and <<attachment>> markers, drops emails over 512 words
├── Stage 2/                           stage 1 and stage 2 notebooks and their outputs (see its README)
│   ├── notebooks/                     01, 02, 03, 03_smoke
│   ├── stage1_comparison/             notebook 01 outputs
│   ├── bullets_t5_cleaned/            notebook 02 outputs: the training data
│   └── stage2_runs/training_logs/     loss curves for the three variants
├── Evaluation/                        all results (see its README)
│   ├── automatic_metrics/             results.csv, bootstrap.csv
│   ├── generations/                   every system's outputs on the 500 eval emails
│   ├── human_eval/                    ratings, key, summary, bootstrap
│   └── human_bullets/                 notebook 04 and its outputs
├── Stage1.ipynb                       first stage-1 attempt (kept for the record; superseded by notebook 01)
├── t5_synthetic_bullets/              its outputs
└── flan_synthetic_bullets/            its outputs
```

The first attempt (`Stage1.ipynb`) summarized the first 30 train emails, which all come from one mailbox, with the subject line pasted in front; flan-t5-base mostly echoed the subject back. Notebook 01 redoes the comparison on a random sample without subjects.

## Running it

**Environment.** Python 3.10 or newer:

```
pip install -r requirements.txt
```

RTX 50-series GPUs need a PyTorch build for CUDA 12.8 or newer: `pip install torch --index-url https://download.pytorch.org/whl/cu128`. Training uses bf16. Don't train T5 in fp16; its activations overflow and the loss becomes NaN.

**Folder layout the notebooks expect.** Every notebook reads `PROJECT_DIR` (an environment variable, or edit the config cell). It defaults to a Google Drive folder for Colab. Inside it, the notebooks expect:

| Notebooks expect | In this repo |
|---|---|
| `Project Files & Data/aeslc_dataset_dict/` | same |
| `bullets/{train,val,test}.jsonl` | `Stage 2/bullets_t5_cleaned/` (run `gunzip train.jsonl.gz` first) |
| `stage2_runs/` | `Stage 2/stage2_runs/` plus the files in `Evaluation/automatic_metrics/` and `Evaluation/generations/` |
| `human_bullets/human_bullets_sheet.csv` | `Evaluation/human_bullets/human_bullets_sheet.xlsx` (save as CSV) |

The simplest setup is a working folder with those names (copies or symlinks), with `PROJECT_DIR` pointing at it.

**Time and hardware.** On one 16 GB GPU: notebook 02 takes well under an hour for all splits, each fine-tuned variant trains in about 13 minutes (5 epochs; best checkpoint at epoch 4), and evaluation adds a few minutes per system. Notebook 01 and the bootstrap run in minutes.

**Model weights** (about 0.9 GB per variant) are not in the repo. Rerunning notebook 03 recreates them; the bootstrap and notebook 04 need them.

## Data

AESLC (Zhang & Tetreault, 2019) is a cleaned subset of the Enron email corpus (Klimt & Yang, 2004). The emails are real messages from Enron employees and contain names and other personal details.
