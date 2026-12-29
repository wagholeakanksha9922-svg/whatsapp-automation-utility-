
import pandas as pd

def main():
    print("MAIN FUNCTION STARTED")

    file_path = "contacts.xlsx"
    df = pd.read_excel(file_path)
    df.columns = df.columns.str.strip().str.lower()

    for index, row in df.iterrows():
        mobile = str(row["mobile no"]).strip()
        message = str(row["text to respond"]).strip()
        attachment = str(row["filepathtoupload"]).strip()

        if not message or message.lower() == "nan":
            continue

        if attachment.lower() == "nan":
            attachment = None

        print("\n--- MESSAGE PREVIEW ---")
        print("To:", mobile)
        print("Message:", message)
        print("Attachment:", attachment)
        print("Status: PREVIEW ONLY - NOT SENT")


if __name__ == "__main__":
    main()
