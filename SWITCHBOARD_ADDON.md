# Switchboard add-on package

This repository packages the existing forked stdio MCP as a native one-service
add-on. The image contains yt-dlp, ffmpeg, the compiled TypeScript MCP and the
pinned Supergateway HTTP adapter. No application protocol changes.

## Native installation

Use a Switchboard Core supporting the native deployment contract:

```bash
./switchboard addon install https://github.com/onogai/yt-dlp-mcp.git --name youtube
```

Use the selected compatible ref while this package is under review. The only
application state is the private `addons/youtube/state/downloads/` directory.
The service is reachable on the shared Docker network at
`http://youtube:8770/mcp`; no host port is published. An existing independently
registered source is not adopted by a fresh install.

## Standalone

```bash
git submodule update --init --recursive
./install_standalone.sh
```

Defaults to the private state directory
`~/.local/share/switchboard-addons/youtube`, network `youtube-standalone`,
and loopback HTTP endpoint `http://127.0.0.1:8770/mcp`. The usual instance,
state-directory and network environment overrides are supported. Deploy again
to retain downloads. No Core or external database is required.

For safety, `YTDLP_IGNORE_CONFIG=1`; the package does not import host cookies,
proxy settings, credentials or old downloaded media. Production migration can
use a clean downloads directory.

## Verification

Docker acceptance verifies native install, retained downloads on redeploy and
standalone MCP discovery. Live metadata and subtitle retrieval depend on
YouTube and are separate from deterministic package acceptance.
