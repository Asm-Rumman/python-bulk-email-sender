# Python Bulk Email Sender

Send personalised emails from a CSV list over SMTP, with a safe preview mode.

## Features
- Fills {name}-style placeholders in the subject and body from CSV columns
- Preview mode is the default: nothing is sent unless you pass --send
- SMTP credentials are read from environment variables, never stored in the code
- Delay between emails to stay within provider limits

## How to run
Needs Python 3.8+ and no extra packages. Sample files are included.

~~~
# 1. preview (sends nothing)
python send_emails.py recipients_sample.csv --subject "Hello {name}" --body-file message_sample.txt

# 2. send for real
export SMTP_HOST=smtp.example.com SMTP_PORT=587
export SMTP_USER=you@example.com SMTP_PASSWORD=your-app-password
python send_emails.py recipients_sample.csv --subject "Hello {name}" --body-file message_sample.txt --send
~~~

## Responsible use
Only email people who have agreed to hear from you, and follow your provider's sending limits. The preview mode was tested; real sending needs your own SMTP account and was not run against a live server.
