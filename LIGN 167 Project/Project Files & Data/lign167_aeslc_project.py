from datasets import load_dataset, Dataset, DatasetDict
import pandas as pd
import re

#dataset to dataframe
aeslc_dataset_train = load_dataset("Yale-LILY/aeslc", split ="train")
train_df = aeslc_dataset_train.to_pandas()
train_df['email_body'] = train_df['email_body'].str.strip()

aeslc_dataset_val = load_dataset("Yale-LILY/aeslc", split ="validation")
val_df = aeslc_dataset_val.to_pandas()
val_df['email_body'] = val_df['email_body'].str.strip()

aeslc_dataset_test = load_dataset("Yale-LILY/aeslc", split="test")
test_df = aeslc_dataset_test.to_pandas()
test_df['email_body'] = test_df['email_body'].str.strip()

def email_cleaner(email):
    #separating the body and last line of the email
    before, newline, after = email.rpartition("\n")
    #removing <<...>> from the last line
    cleaned_after = re.sub(r'<<.*?>>', '', after).strip()
    #if the final line is exactly one word not ending in a comma
    if (len(cleaned_after) != 0) and (" " not in cleaned_after) and (cleaned_after[-1] != ","):
        #remove final line
        email = before
    else:
        email = (before + newline + cleaned_after).strip()
    return email

train_df['email_body'] = train_df['email_body'].apply(email_cleaner)
val_df['email_body'] = val_df['email_body'].apply(email_cleaner)
test_df['email_body'] = test_df['email_body'].apply(email_cleaner)

#dropping emails over 512 tokens
final_train_df = train_df[train_df['email_body'].str.split().str.len() <= 512]
final_val_df = val_df[val_df['email_body'].str.split().str.len() <= 512]
final_test_df = test_df[test_df['email_body'].str.split().str.len() <= 512]

aeslc_dataset_dict = DatasetDict({
    "train": Dataset.from_pandas(final_train_df, preserve_index=False),
    "validation": Dataset.from_pandas(final_val_df, preserve_index=False),
    "test": Dataset.from_pandas(final_test_df, preserve_index=False)
})
aeslc_dataset_dict.save_to_disk("aeslc_dataset_dict")