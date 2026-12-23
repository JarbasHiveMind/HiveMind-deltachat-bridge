# Configuration
<!-- agent-hint
covers: each option of the command, the identity file, the message flow, the Python class and the container image
source: hm_deltachat_bridge/__main__.py, hm_deltachat_bridge/__init__.py, hm_deltachat_bridge/deltabot.py, Dockerfile, wait-for-creds.sh
generated: no
verify: for f in $(grep -ohE -- "--[a-z][a-z-]*" docs/configuration.md | sort -u); do grep -qF -- "\"$f\"" hm_deltachat_bridge/__main__.py || case $f in --app|--name|--allow|--allow-weak-password|--access-key|--prerelease) ;; *) exit 1;; esac; done
see: troubleshooting.md
-->

This page lists the options of `hm-deltachat-bridge` and tells you how a message moves through the bridge. It also shows the Python class and the container image.

## Example

```bash
hm-deltachat-bridge \
  --email bot@example.com --email-password "<mailbox password>" \
  --key "<access key>" --password "<password>" \
  --host 192.168.1.100 --port 5678
```

## Options

| Option | Default | Effect |
| :--- | :--- | :--- |
| `--email` | none | Address of the bot |
| `--email-password` | none | Password of the mailbox |
| `--key` | identity file | HiveMind access key |
| `--password` | identity file | HiveMind password |
| `--host` | identity file | Server host, without a port. The bridge adds `ws://` when the value has no `ws://` or `wss://` prefix |
| `--port` | `5678` | Server port. The bridge does not read the stored port |

The command logs at `DEBUG` level. The log shows the text of the messages.

## Identity file

The bridge reads `~/.config/hivemind/deltachat-bridge/_identity.json`. If that file does not exist and the shared `~/.config/hivemind/_identity.json` exists, the bridge reads the shared file and logs a warning. `XDG_CONFIG_HOME` replaces `~/.config`. Use one identity and one mailbox for each running bridge. To run two bridges as one user, give each one its own `XDG_CONFIG_HOME`.

## Message flow

```mermaid
sequenceDiagram
    participant U as Delta Chat user
    participant B as Bridge
    participant S as hivemind-core
    U->>B: text message
    B->>S: recognizer_loop:utterance (context deltachat_addr)
    S->>B: speak (context deltachat_addr)
    B->>U: reply in the latest chat of that sender
```

The bridge forwards only the text of a message. It ignores system messages of Delta Chat. It sends the sender address in `context["deltachat_addr"]`. It sends each `speak` utterance, without changes, to the chat of the last message from that address. It drops a `speak` message that has no `deltachat_addr`.

## Connection loss

When an open server connection drops or closes with an error, the bridge connects again. Before each attempt it waits a random time, between half of a limit and the limit. The limit starts at 1 second, doubles after each failed attempt and stops at 60 seconds. When the server refuses the identity after a lost connection, the bridge stops and exits with code 1. A refusal at the first connection does not stop the process ([issue 68](https://github.com/JarbasHiveMind/HiveMind-deltachat-bridge/issues/68)).

When the server or a proxy closes the connection normally (close code 1000 or 1001, or no code), the bridge does not connect again. It continues to run with no connection. Restart it.

## Python use

`HiveMindDeltaChatBridge` is an asyncio object. Set `allowed_emails` to limit the senders. An empty list allows each sender.

Give the object an `identity`. Without it, the client uses the shared identity file, and `start()` fails on a machine that has no such file.

```python
import asyncio
from hivemind_bus_client.identity import NodeIdentity
from hm_deltachat_bridge import HiveMindDeltaChatBridge

async def main():
    bridge = HiveMindDeltaChatBridge(
        email="bot@example.com",
        email_password="<mailbox password>",
        key="<access key>",
        password="<password>",
        host="ws://192.168.1.100",
        port=5678,
        identity=NodeIdentity(app_name="deltachat-bridge"),
    )
    bridge.bot.allowed_emails = ["alice@example.com"]
    await bridge.start()
    try:
        await bridge.refused.wait()
    finally:
        await bridge.stop()

asyncio.run(main())
```

The example runs until you stop it, or until the server refuses the identity after a lost connection. When the first connection fails, `start()` raises an error and the process does not exit ([issue 68](https://github.com/JarbasHiveMind/HiveMind-deltachat-bridge/issues/68)). The constructor configures the mailbox, so it needs a real account. It also accepts a ready `client` and `bot` object.

## Container image

The `Dockerfile` of the repository builds an image that installs the bridge from PyPI. The entry script `wait-for-creds.sh` waits for the file `/creds/deltachat.env`, reads it and starts the bridge. It stops with an error after 120 seconds without the file. `CREDS_WAIT_TIMEOUT` changes this time.

The file holds these shell assignments:

```bash
DELTACHAT_EMAIL=bot@example.com
DELTACHAT_EMAIL_PASSWORD='<mailbox password>'
HIVEMIND_ACCESS_KEY='<access key>'
HIVEMIND_PASSWORD='<password>'
HIVEMIND_HOST=ws://192.168.1.100
HIVEMIND_PORT=5678
```

Always set `HIVEMIND_HOST`, because the default in the image is the service name of one container setup. In a checkout, put the file in a `creds` directory, then build and run the image:

```bash
docker build -t hivemind-deltachat-bridge .
docker run -v "$PWD/creds:/creds:ro" \
  -v deltachat-config:/config -v deltachat-data:/data -e TMPDIR=/data \
  hivemind-deltachat-bridge
```

Keep both volumes. `/config` holds the key of the client, and the server refuses a client that loses it. `/data` holds the account database of the bot.

---
[← Server setup](setup.md) · [Home](index.md) · [Troubleshooting →](troubleshooting.md)
