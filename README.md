
# WhatsApp Automation Utility

## Project Overview
This project is a Python-based utility that reads contact details and message information from an Excel file and displays message previews.

## Features
- Reads contact data from an Excel file.
- Extracts mobile numbers and message text.
- Checks attachment information.
- Skips empty messages.
- Displays message previews.
- WhatsApp message sending is disabled.

## Technologies Used
- Python
- Pandas
- Excel

## Project Structure
```text
whatsapp-automation-utility/
│
├── main.py
├── config.py
├── contacts.xlsx
├── excel_reader.py
├── test_sender.py
├── whatsapp_sender.py
└── services/
    └── whatsapp_sender.py
```

## How to Run
1. Install required libraries:
   `pip install pandas openpyxl`

2. Run the program:
   `python main.py`

## Output
The program displays:
- Mobile number
- Message
- Attachment information
- Status: PREVIEW ONLY - NOT SENT

## Note
This is an educational internship assignment. It currently displays message previews only. It does not send actual WhatsApp messages.
