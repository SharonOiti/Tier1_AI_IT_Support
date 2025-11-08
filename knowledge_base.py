# knowledge_base.py
# -----------------
# This script simulates a Tier 1 IT Support knowledge base.
# It reads historical support tickets from a CSV file,
# maps them to solutions using ai_chatbot.py,
# displays them in the terminal, and logs them to a file.

import pandas as pd
from ai_chatbot import ask_support
import datetime

# Path to your CSV file (make sure this file exists in the project directory)
TICKET_FILE = "tickets.csv"

# Path to the log file where results will be stored
LOG_FILE = "knowledge_base.log"

def load_tickets(file_path: str):
    """
    Load support tickets from a CSV file.
    Expects columns: Name, Issue, Resolution, Duration_Min.
    Returns a pandas DataFrame.
    """
    try:
        df = pd.read_csv(file_path)
        return df
    except Exception as e:
        print(f"Error loading tickets: {e}")
        return pd.DataFrame()  # return empty dataframe if error occurs

def log_output(content: str):
    """
    Append output content to a log file with a timestamp.
    """
    with open(LOG_FILE, "a") as log:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log.write(f"\n[{timestamp}]\n{content}\n")

def display_knowledge_base(df: pd.DataFrame):
    """
    Loop through each ticket in the DataFrame and display
    the issue alongside the AI Tier 1 support solution.
    """
    print("\nCreating AI Knowledge Base...\n")

    if df.empty:
        print("No tickets found. Please check your CSV file.")
        return

    session_log = []  # collect logs for this session

    for _, row in df.iterrows():
        issue = row["Issue"]
        resolution = row["Resolution"]
        duration = row["Duration_Min"]
        user = row["Name"]

        # Ask our chatbot for additional guidance
        ai_solution = ask_support(issue)

        entry = (
            f"User: {user}\n"
            f"Issue: {issue}\n"
            f"Resolution (historical): {resolution}\n"
            f"Duration (minutes): {duration}\n"
            f"AI Suggested Solution: {ai_solution}\n"
            + "-" * 60
        )

        print(entry)           # Print to console
        session_log.append(entry)  # Save to log buffer

    # Write entire session to log file
    log_output("\n".join(session_log))

if __name__ == "__main__":
    tickets_df = load_tickets(TICKET_FILE)
    display_knowledge_base(tickets_df)