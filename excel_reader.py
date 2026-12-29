import pandas as pd
import os

file_path = "input/contacts.xlsx"

df = pd.read_excel(file_path)

df.columns = df.columns.str.strip().str.lower()

for index, row in df.iterrows():

    mobile = str(row["mobile no"]).strip()
    message = str(row["text to respond"]).strip()
    attachment = str(row["filepathtoupload"]).strip()

    if not message or message.lower() == "nan":
        print("Skipping row", index + 1, "- Message is empty")
        continue

    print("Mobile:", mobile)
    print("Message:", message)

    if attachment and attachment.lower() != "nan":
        if os.path.exists(attachment):
            print("Attachment found:", attachment)
        else:
            print("Attachment not found:", attachment)
    else:
        print("No attachment")

    print("-------------------")