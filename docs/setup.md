# Server setup
<!-- agent-hint
covers: the steps from a server with no clients to the first reply in Delta Chat
source: hm_deltachat_bridge/__main__.py, hm_deltachat_bridge/__init__.py
generated: no
verify: for f in $(grep -ohE -- "--[a-z][a-z-]*" docs/setup.md | sort -u); do grep -qF -- "\"$f\"" hm_deltachat_bridge/__main__.py || case $f in --app|--name|--allow|--allow-weak-password|--access-key|--prerelease|--python) ;; *) exit 1;; esac; done
see: configuration.md
-->

This page takes you from a server with no clients to a reply in a Delta Chat chat. The server needs an agent, which answers the messages. With no agent, a question gets no answer.

## Example

On the server, add a client for the bridge. The command prints the access key and the password:

```bash
hivemind-core add-client --name deltachat-bridge --allow recognizer_loop:utterance
```

The command also prints the node ID of the client. `allow-msg` and `reset-noise-pin` use it.

Read the [invite link](account.md#invite-link) of the bot before you start the bridge. On the bridge machine, store the credentials and start the bridge with the mailbox login of the bot:

```bash
hivemind-client --app deltachat-bridge set-identity \
  --key "<access key>" --password "<password>" --host ws://192.168.1.100
hm-deltachat-bridge --email bot@example.com --email-password "<mailbox password>"
```

## Steps

1. Install [hivemind-core](https://github.com/JarbasHiveMind/HiveMind-core) on the server, set up its agent, then start it. By default, the agent is OpenVoiceOS. The server connects to its message bus at `127.0.0.1:8181`.

   [Install and run a server](https://github.com/JarbasHiveMind/HiveMind-core/blob/dev/docs/install-and-run.md) shows how to select another agent.

   ```bash
   uv venv
   . .venv/bin/activate
   uv pip install --prerelease=allow hivemind-core
   hivemind-core listen
   ```

2. Add the client with `add-client`, as in the example. A client can send only the message types that the server allows. The bridge sends one type, `recognizer_loop:utterance`.

   For a client that exists, give its node ID or its access key. `add-client` prints the node ID, and `hivemind-core list-clients` shows it. The server does not accept the client name here:

   ```bash
   hivemind-core allow-msg recognizer_loop:utterance "<node id>"
   ```

   If you give your own `--password` to `add-client`, make it long and random. The server refuses a password that is easy to guess. It checks the password again at each connection, so `--allow-weak-password` alone does not make a weak password usable.

3. Get a mailbox for the bot. See [Bot mailbox](account.md).

4. Install the bridge on the bridge machine. Use Linux on x86_64 or aarch64.

   ```bash
   uv venv --python 3.13
   . .venv/bin/activate
   uv pip install --prerelease=allow HiveMind-deltachat-bridge
   ```

5. Store the server credentials. Use the application name `deltachat-bridge`, which is the name that the bridge reads.

   ```bash
   hivemind-client --app deltachat-bridge set-identity \
     --key "<access key>" --password "<password>" --host ws://192.168.1.100
   ```

   The command prints the path of the identity file, `~/.config/hivemind/deltachat-bridge/_identity.json`. The first run also prints the public key of the client.

   Test the connection before you start the bridge:

   ```bash
   hivemind-client --app deltachat-bridge test-identity
   ```

   On success, the command prints `== Identity successfully connected to HiveMind!`.

6. Read the invite link of the bot with the snippet in [Invite link](account.md#invite-link). Do this first, because the snippet must not run while the bridge runs. Then start the bridge.

   ```bash
   hm-deltachat-bridge --email bot@example.com --email-password "<mailbox password>"
   ```

   The bridge logs `== connected to DeltaChat` and then `== connected to HiveMind`.

   The bridge connects to port 5678. It does not read a port from the identity file. If your server uses a different port, give it with `--port`.

7. In a Delta Chat app, open the invite link of the bot or scan its QR code, then send a message. The address alone does not give an encrypted chat, and the bridge shows no link ([issue 70](https://github.com/JarbasHiveMind/HiveMind-deltachat-bridge/issues/70)). See [Invite link](account.md#invite-link).

---
[← Bot mailbox](account.md) · [Home](index.md) · [Configuration →](configuration.md)
