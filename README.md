sa-chatops-errbot
=================

[![Build Status](https://travis-ci.com/softasap/sa-chatops-errbot.svg?branch=master)](https://travis-ci.com/softasap/sa-chatops-errbot)

Installs [errbot](http://errbot.io/) — a Python chatbot for chatops (Slack, IRC, XMPP, Telegram and more) — into a dedicated virtualenv and wires it as a service (systemd by default, supervisor optional).

Upstream project status
-----------------------

Errbot upstream is **alive but slow-moving**: the latest PyPI release is **6.2.1 (2026-06-06)**, roughly one release per year or two; the previous one (6.2.0) shipped on 2024-01-01. See [PyPI: errbot](https://pypi.org/project/errbot/) and [github.com/errbotio/errbot](https://github.com/errbotio/errbot). Not discontinued, but plan for a quiet release cadence. Errbot 6.x requires **Python >= 3.10** (tested upstream on 3.10–3.13).

Important upstream change affecting this role: **errbot 6.2.0 removed the built-in Slack / SlackRTM backends.** Slack support now ships as the `slack` pip extra (`errbot-backend-slackv3`). This role installs `errbot[slack]` automatically when `errbot_effective_backend: "Slack"`; the old `slackclient` package (Slack RTM API, discontinued by Slack in 2019) is **no longer installed**.

Example of usage:

Simple

```YAML

     - {
         role: "sa-chatops-errbot"
       }


```

Advanced

```YAML

     - {
         role: "sa-chatops-errbot",
         errbot_effective_backend: "Slack",
         errbot_effective_token: "xoxb-your-slack-bot-token",
         errbot_admins: ["you@yourteam"],
         errbot_chatroom_presence: ["#botplayground"]
       }


```

Requirements
------------

* Supported platforms: Ubuntu jammy/noble, Debian bookworm/trixie, EL9, Alpine.
* errbot 6.x needs Python >= 3.10. Ubuntu/Debian/Alpine use the distro `python3`; EL9's default `python3` is 3.9, so the role installs the distro `python3.12` application package there and builds the venv with it.
* For the Slack backend you need a Slack bot token (Legacy RTM tokens do not work with errbot-backend-slackv3 — use a socket-mode/bot token).
* Alpine/OpenRC hosts: `errbot_startup: systemd` means "native service manager" — the role renders an OpenRC unit (`/etc/init.d/errbot`) there.

Role variables (most used)
--------------------------

| Variable | Default | Meaning |
|----------|---------|---------|
| `errbot_effective_backend` | `"Slack"` | Chat backend selector (`Slack`, `IRC`, `XMPP`, `Telegram`, `Text`). Backends with a pip extra get `errbot[extra]` installed automatically. The rendered config `BACKEND` uses the backend plugin name — `Slack` renders `BACKEND = 'SlackV3'` (the plugin shipped by `errbot[slack]`; a config saying `'Slack'` dies at startup with PluginNotFoundException). |
| `errbot_effective_token` | placeholder | Backend credential (Slack bot token etc). |
| `errbot_startup` | `systemd` | Service manager: `systemd` or `supervisor`. `supervisor` is installed by the role when selected (EPEL is added on EL for it). |
| `errbot_user` | `errbot` | System user running the bot. |
| `errbot_install_dir` | `/opt/errbot` | Config + venv home (`venv/` inside). |
| `errbot_data_dir` | `/opt/errbot/data` | Bot persistent data (must be writable by `errbot_user`). |
| `errbot_log_dir` | `/var/log/errbot` | Log directory (`err.log` inside). |
| `errbot_extra_deps` | `[]` | Extra pip packages installed into the bot venv (plugin deps). |
| `option_install_supervisor` | `false` | Legacy flag kept for compatibility; use `errbot_startup: supervisor` instead. |

The full errbot configuration surface (prefix, ACLs, chatrooms, XMPP/IRC tuning, storage, logging, Sentry) is exposed as `errbot_*` variables — see `defaults/main.yml`, which mirrors the upstream `config-template.py` comments.

Dropped during the modernization port (documented behavior changes):

* Vendored `sa-python`/`sa-python3` source builds of Python 3.7.2 are gone — errbot 6.x cannot run on 3.7, and every supported distro ships a suitable python3. `option_install_python` no longer has effect.
* Vendored `sa-supervisord` tasks are replaced by a distro-tracked `supervisor` package install.
* `slackclient` dependency replaced by the `errbot[slack]` extra (upstream backend split, see above).

Usage with ansible galaxy workflow
----------------------------------

If you installed the `sa-chatops-errbot` role using the command


`
   ansible-galaxy install softasap.sa-chatops-errbot
`

the role will be available in the folder `library/softasap.sa-chatops-errbot`
Please adjust the path accordingly.

```YAML

     - {
         role: "softasap.sa-chatops-errbot"
       }

```

Testing
-------

Molecule scenarios (Poetry-driven):

* `molecule/default` — libvirt VMs: ubuntu2404, debian13, rocky9, alpine319. `make molecule-libvirt` (full) / `make molecule-libvirt-converge` (iteration gate).
* `molecule/docker` — geerlingguy systemd containers: ubuntu2404, ubuntu2604. `make molecule-docker`. Verifier skips systemd-dependent assertions there (`docker_test` convention).

The verifier checks the venv layout, runs the installed `errbot --version` binary and cross-checks it against an `import errbot` round-trip through the venv python, and `exec`s the rendered `config.py` as a functional check.

Standalone box provisioning: see `box-example/` in sibling roles for the modern env-driven `provision_box.sh` pattern (this role ships no box-example of its own).

## Migration notes

### From 0.9.0

- `option_install_python` — removed. The vendored Python source builds are gone and the role installs the distro python3 unconditionally.

Copyright and license
---------------------

Code is dual licensed under the [BSD 3 clause] (https://opensource.org/licenses/BSD-3-Clause) and the [MIT License] (http://opensource.org/licenses/MIT). Choose the one that suits you best.

Reach us:

Subscribe for roles updates at [FB] (https://www.facebook.com/SoftAsap/)

Join gitter discussion channel at [Gitter](https://gitter.im/softasap)

Discover other roles at  http://www.softasap.com/roles/registry_generated.html

visit our blog at http://www.softasap.com/blog/archive.html 
