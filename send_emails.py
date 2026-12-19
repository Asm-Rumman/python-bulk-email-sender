#!/usr/bin/env python3
"""Send personalised emails from a CSV list using SMTP.

The CSV needs an 'email' column; every other column can be used in the message as {column}.
It runs in preview mode unless you pass --send, so nothing is emailed by accident.

Credentials come from environment variables (never put passwords in the code):
    SMTP_HOST, SMTP_PORT (default 587), SMTP_USER, SMTP_PASSWORD

Usage:
    python send_emails.py recipients_sample.csv --subject "Hello {name}" --body-file message_sample.txt
    python send_emails.py recipients_sample.csv --subject "Hello {name}" --body-file message_sample.txt --send
"""
import argparse
import csv
import os
import smtplib
import time
from email.message import EmailMessage


def load_recipients(path):
    with open(path, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    if rows and "email" not in rows[0]:
        raise SystemExit("The CSV must have an 'email' column.")
    return rows


def build_message(sender, row, subject, body):
    """Fill {placeholders} from the CSV row and return an EmailMessage."""
    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = row["email"]
    msg["Subject"] = subject.format_map(row)
    msg.set_content(body.format_map(row))
    return msg


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("csv_file")
    parser.add_argument("--subject", required=True)
    parser.add_argument("--body-file", required=True, help="text file with the message; may contain {name} style placeholders")
    parser.add_argument("--send", action="store_true", help="really send (default is preview only)")
    parser.add_argument("--delay", type=float, default=2.0, help="seconds to wait between emails")
    args = parser.parse_args()

    rows = load_recipients(args.csv_file)
    with open(args.body_file, encoding="utf-8") as handle:
        body = handle.read()
    sender = os.environ.get("SMTP_USER", "you@example.com")

    if not args.send:
        for row in rows:
            msg = build_message(sender, row, args.subject, body)
            print(f"--- To: {msg['To']} | Subject: {msg['Subject']}\n{msg.get_content()}")
        print(f"Preview only: {len(rows)} email(s). Add --send to send them.")
        return

    host = os.environ["SMTP_HOST"]
    port = int(os.environ.get("SMTP_PORT", "587"))
    with smtplib.SMTP(host, port) as server:
        server.starttls()
        server.login(os.environ["SMTP_USER"], os.environ["SMTP_PASSWORD"])
        for row in rows:
            server.send_message(build_message(sender, row, args.subject, body))
            print(f"Sent to {row['email']}")
            time.sleep(args.delay)


if __name__ == "__main__":
    main()
