# Mail Checker

A small Python script that shows your unread emails in the terminal.
It uses IMAP, needs no extra packages, and does not mark emails as read.

## Requirements

- Python 3.7 or newer
- An email account with IMAP access
- For Gmail: an [app password](https://myaccount.google.com/apppasswords)
  (turn on 2-Step Verification first)

## Setup

### Linux

```bash
bash setup.sh
python3 mailchecker.py
```

### Windows

Double-click `setup.bat`, then run this in the project folder:

```bat
py mailchecker.py
```

If `py` is not found, use `python`. In Git Bash you can use `bash setup.sh`.

## Settings

Setup saves your settings in `~/.config/mailchecker.conf`
(Windows: `C:\Users\<you>\.config\mailchecker.conf`).
Run setup again to change them.

The password is stored as plain text, so use an app password and never
share or commit this file.

## Troubleshooting

| Problem | Fix |
|---|---|
| `AUTHENTICATIONFAILED` | Check the email address and use an app password |
| `Config file not found` | Run setup first |
| `No such file or directory` | Run the command inside the project folder |

Outlook and Hotmail accounts generally don't work, as they require OAuth2.
