# Human-written bullets test set

`human_bullets_sheet`: 40 emails picked at random (seed 167) from the 500 eval emails. Excluded: the 50 used in the human eval, and emails under 30 or over 250 words. Median length 68 words; about 2,900 words in total.

## How to fill it in
- Read the email. Write the **2–4 bullet points you'd jot down before writing this email**, one per column (`bullet_1`–`bullet_4`). Leave unused columns empty.
- **Use your own words**: short notes like "meeting moved to Fri", not copied sentences.
- **Don't look at the T5 bullets** for these emails (in `bullets_t5_cleaned` or `generations/`) before writing.
- Skip greetings and sign-offs. Write the points the email has to get across.
- One writer per email: put your initials in `writer`. Split the rows among yourselves (e.g. rows 2–14, 15–27, 28–41).
- Use `notes` for anything odd (e.g. "automated notice, nothing to summarize"). Still write bullets if you can.
- Don't sort, delete or reorder rows; `id` links each row back to the test set.

## Next
When it's filled in, notebook 04 runs all six systems on these bullets, compares them with the T5 bullets on the same 40 emails, and measures how extractive the human bullets are.
