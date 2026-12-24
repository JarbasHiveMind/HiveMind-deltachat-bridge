# HiveMind DeltaChat Bridge
<!-- agent-hint
covers: what the bridge is, how to install it and one quickstart
source: hm_deltachat_bridge/__main__.py, pyproject.toml
generated: no
verify: for f in $(grep -ohE -- "--[a-z][a-z-]*" readme.md | sort -u); do grep -qF -- "\"$f\"" hm_deltachat_bridge/__main__.py || case $f in --app|--name|--allow|--allow-weak-password|--access-key|--prerelease|--python) ;; *) exit 1;; esac; done
see: docs/index.md
-->

This bridge connects a [Delta Chat](https://delta.chat) account to a [HiveMind](https://github.com/JarbasHiveMind/HiveMind-core) server (`hivemind-core`). A user sends a message to the bot. The bridge sends the text to the server, and returns each `speak` reply to the chat of the last message from that user. The bridge is a HiveMind satellite.

```text
Delta Chat  <->  hm-deltachat-bridge  <->  hivemind-core
```

## Requirements

- Linux on x86_64 or aarch64, with Python 3.11, 3.12 or 3.13. The `deltachat` package publishes no wheel for other systems or for later Python versions.
- A `hivemind-core` server that the bridge can reach. The server needs an agent, which answers the messages.
- A mailbox for the bot. See [Bot mailbox](docs/account.md).

## Install

```bash
uv venv --python 3.13
. .venv/bin/activate
uv pip install --prerelease=allow HiveMind-deltachat-bridge
```

## Quickstart

The server must run (`hivemind-core listen`) with an agent. With no agent, a question gets no answer. [Server setup](docs/setup.md) shows these steps.

On the server, add a client for the bridge. The command prints the access key and the password:

```bash
hivemind-core add-client --name deltachat-bridge --allow recognizer_loop:utterance
```

A user needs the invite link or the QR code of the bot. The address alone does not give an encrypted chat, and the bridge shows no link ([issue 70](https://github.com/JarbasHiveMind/HiveMind-deltachat-bridge/issues/70)). Read the link before you start the bridge. [Bot mailbox](docs/account.md#invite-link) shows how to read it.

On the bridge machine, store the credentials and start the bridge with the mailbox login of the bot:

```bash
hivemind-client --app deltachat-bridge set-identity \
  --key "<access key>" --password "<password>" --host ws://192.168.1.100
hm-deltachat-bridge --email bot@example.com --email-password "<mailbox password>"
```

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Index](docs/index.md) | The reading order |
| [Bot mailbox](docs/account.md) | The mailbox of the bot and who can reach it |
| [Server setup](docs/setup.md) | The full path from the server to the first reply |
| [Configuration](docs/configuration.md) | Options, identity file, message flow, Python use, container image |
| [Troubleshooting](docs/troubleshooting.md) | Errors and their repair |
| [HiveMind community docs](https://jarbashivemind.github.io/HiveMind-community-docs/integrations/deltachat/) | The page about this bridge in the docs of the HiveMind network |

## License

Apache 2.0. See [LICENSE](LICENSE).
