"""Native and standalone packaging of the existing yt-dlp MCP."""
import os
from pathlib import Path
import subprocess
import sys

from switchboard_shared import deployment as shared


def deploy(standalone: bool) -> None:
    root = Path(__file__).resolve().parent
    values = shared.read_environment(standalone_name="youtube" if standalone else None)
    state = Path(values["SWITCHBOARD_ADDON_STATE_DIR"])
    name, network = values["SWITCHBOARD_ADDON_INSTANCE_NAME"], values["SWITCHBOARD_NETWORK"]
    os.umask(0o077)
    owned = shared.check_namespace(shared.inspect_containers(), name, state, network)
    shared.ensure_network(network, standalone=standalone)
    state.mkdir(parents=True, mode=0o700, exist_ok=True)
    shared.private_directory(state)
    downloads = state / "downloads"
    if not any(state.iterdir()):
        if owned:
            raise shared.DeploymentError("Retained downloads directory is missing")
        shared.private_directory(downloads, create=True)
    shared.private_directory(downloads)
    rendered = shared.single_service_compose(
        (root / "compose.addon.yaml").read_text(), "youtube", name,
        standalone_port=8770 if standalone else None)
    shared.compose_up(root, rendered, values, wait_timeout=240)


if __name__ == "__main__":
    try:
        if sys.argv[1:] not in ([], ["--standalone"]):
            raise shared.DeploymentError("Unknown deployment arguments")
        deploy(sys.argv[1:] == ["--standalone"])
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(f"YouTube deployment failed: {exc}", file=sys.stderr)
        sys.exit(1)
