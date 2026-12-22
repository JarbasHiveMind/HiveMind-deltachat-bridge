# HiveMind DeltaChat Bridge documentation
<!-- agent-hint
covers: the reading order of the docs and one line for each page
source: docs/
generated: no
verify: diff <(ls docs/*.md | grep -v index.md | xargs -n1 basename | sort) <(grep -o "([a-z0-9-]*\.md)" docs/index.md | tr -d "()" | sort -u)
see: ../readme.md
-->

With this bridge, a user talks to a HiveMind server from a Delta Chat app.

The bot is one Delta Chat account. Each message to it goes to the server as an utterance.

A user needs the invite link or the QR code of the bot. The address alone does not give an encrypted chat, and the bridge shows no link ([issue 70](https://github.com/JarbasHiveMind/HiveMind-deltachat-bridge/issues/70)). See [Bot mailbox](account.md#invite-link).

## Quickstart

```bash
uv pip install --prerelease=allow HiveMind-deltachat-bridge
```

On the server, add a client for the bridge. The command makes the access key and the password:

```bash
hivemind-core add-client --name deltachat-bridge --allow recognizer_loop:utterance
```

```text
Database backend: SQLiteDB
Credentials added to database!

Node ID: 1
Admin Privileges: False
Friendly Name: deltachat-bridge
Access Key: d9f07db000d165b549f29f55da540b7f
Password: cf1acc288ad8992cb0390dc00b9249f4
Allowed Message Types: recognizer_loop:utterance
```

On the bridge machine, store the credentials and start the bridge with the mailbox login of the bot:

```bash
hivemind-client --app deltachat-bridge set-identity \
  --key "<access key>" --password "<password>" --host ws://192.168.1.100
hm-deltachat-bridge --email bot@example.com --email-password "<mailbox password>"
```

## Pages

| Page | What you get there |
| :--- | :--- |
| [Bot mailbox](account.md) | The mailbox of the bot and who can reach it |
| [Server setup](setup.md) | The full path from the server to the first reply |
| [Configuration](configuration.md) | Options, identity file, message flow, Python use |
| [Troubleshooting](troubleshooting.md) | Errors and their repair |
