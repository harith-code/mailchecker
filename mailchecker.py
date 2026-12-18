#!/usr/bin/env python3
"""
mailchecker.py - prints a summary of your unread emails in the terminal.

Usage:
  python3 mailchecker.py --setup   (save your mail settings)
  python3 mailchecker.py           (show unread emails)
"""

import configparser
import email
import getpass
import imaplib
import os
import sys
from datetime import datetime
from email.header import decode_header, make_header

CONFIG_PATH = os.path.expanduser("~/.config/mailchecker.conf")
MAX_SHOW = 15  # how many unread emails to list


def load_config():
    if not os.path.exists(CONFIG_PATH):
        sys.exit(f"Config file not found: {CONFIG_PATH}\nRun: mailchecker.py --setup")
    cfg = configparser.ConfigParser(interpolation=None)  # allows % in passwords
    cfg.read(CONFIG_PATH, encoding="utf-8")
    m = cfg["mail"]
    return m["server"], m["email"], m["password"]


def setup():
    """Ask for mail settings and save them outside the project folder."""
    server = input("IMAP server [imap.gmail.com]: ").strip() or "imap.gmail.com"
    user = input("Email address: ").strip()
    password = getpass.getpass("App password (typing is hidden): ").strip()
    if "gmail" in server:
        password = password.replace(" ", "")  # Google shows it with spaces
    if not user or not password:
        sys.exit("Email and password cannot be empty.")

    cfg = configparser.ConfigParser(interpolation=None)
    cfg["mail"] = {"server": server, "email": user, "password": password}
    os.makedirs(os.path.dirname(CONFIG_PATH), exist_ok=True)
    fd = os.open(CONFIG_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        cfg.write(f)
    if os.name != "nt":
        os.chmod(CONFIG_PATH, 0o600)
    print(f"Saved: {CONFIG_PATH}")


def clean(value):
    """Decode headers like =?UTF-8?B?...?= into readable text."""
    if not value:
        return ""
    try:
        return str(make_header(decode_header(value)))
    except (LookupError, ValueError):  # unknown or broken encoding
        return str(value)


def main():
    # stop emojis from crashing older Windows terminals
    sys.stdout.reconfigure(errors="replace")

    if "--setup" in sys.argv:
        setup()
        return

    server, user, password = load_config()

    try:
        imap = imaplib.IMAP4_SSL(server)
        imap.login(user, password)
    except Exception as e:
        sys.exit(f"Could not log in: {e}")

    imap.select("INBOX", readonly=True)  # readonly: won't mark mails as read
    status, data = imap.search(None, "UNSEEN")
    ids = data[0].split()
    total = len(ids)

    today = datetime.now().strftime("%A, %d %B %Y")
    print("=" * 60)
    print(f"  Good morning! {today}")
    print(f"  Account: {user}")
    print("=" * 60)

    if total == 0:
        print("  No unread emails. Enjoy your day!")
    else:
        print(f"  You have {total} unread email(s):\n")
        for num in reversed(ids[-MAX_SHOW:]):  # newest first
            _, msg_data = imap.fetch(
                num, "(BODY.PEEK[HEADER.FIELDS (FROM SUBJECT DATE)])"
            )
            msg = email.message_from_bytes(msg_data[0][1])
            sender = clean(msg["From"])
            subject = clean(msg["Subject"]) or "(no subject)"
            print(f"  From   : {sender[:50]}")
            print(f"  Subject: {subject[:60]}")
            print("  " + "-" * 40)
        if total > MAX_SHOW:
            print(f"  ...and {total - MAX_SHOW} more.")

    print("=" * 60)
    imap.logout()


if __name__ == "__main__":
    main()
