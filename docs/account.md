# Bot mailbox
<!-- agent-hint
covers: which mailbox the bot needs, where its data goes and who can write to it
source: hm_deltachat_bridge/deltabot.py
generated: no
verify: for f in $(grep -ohE -- "--[a-z][a-z-]*" docs/account.md | sort -u); do grep -qF -- "\"$f\"" hm_deltachat_bridge/__main__.py || case $f in --app|--name|--allow|--allow-weak-password|--access-key|--prerelease) ;; *) exit 1;; esac; done
see: setup.md
-->

The bot logs in to one mailbox. This page tells you what that mailbox must have and what the bridge stores about it.

## Get a mailbox

The bridge gives the address and the password to the Delta Chat library, and the library configures the account. Use one of these:

- A chatmail relay. A relay is a mail server made for Delta Chat, and [chatmail.at](https://chatmail.at) describes it. A `POST` request to `https://<relay>/new` returns an address and its password as JSON.
- An email account with IMAP and SMTP access. If your provider requires an app password, use it.

The operator of the mail server holds the mailbox. Select a server that you trust.

## Start with the login

```bash
hm-deltachat-bridge --email bot@example.com --email-password "<mailbox password>"
```

The options have no environment variable form. A password on the command line is visible to other users of the machine in the process list.

## Account database

The library stores the account database in the temporary directory, as `HiveMindDeltaChatBridge_<address>`. The database holds the account and its encryption keys. Many systems clear the temporary directory at start-up. To keep the database, set `TMPDIR` to an existing persistent directory before you start the bridge.

## Invite link

A user needs the invite link or the QR code of the bot. The address alone does not give an encrypted chat, and the bridge shows no link ([issue 70](https://github.com/JarbasHiveMind/HiveMind-deltachat-bridge/issues/70)).

The Delta Chat library returns the link for the account. From Python:

```python
from hm_deltachat_bridge.deltabot import DeltaChatBot

bot = DeltaChatBot(email="bot@example.com", password="<mailbox password>")
print(bot.account.get_setup_contact_qr())
```

Run it with the same `TMPDIR` as the bridge, because the link belongs to the account database. Do not run it while the bridge runs. Give the link to each user. In the Delta Chat app, the user opens the link or scans it as a QR code.

## Who can reach the server

The bridge accepts a message from each sender. Each person who can reach the bot, for example with its invite link, can send utterances to your server. The command has no option to limit the senders. To limit them, start the bridge from Python and set `allowed_emails`. See [Configuration](configuration.md#python-use).

A chat that starts from the invite link is encrypted between the user and the bot. The bridge and the server read the text.

---
[Home](index.md) · [Server setup →](setup.md)
