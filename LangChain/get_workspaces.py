import os
import json
import glob
import win32gui
import win32process
from urllib.parse import urlparse, unquote

# VS Code workspace metadata directory
WORKSPACE_DIR = os.path.expandvars(r"%APPDATA%\Code\User\workspaceStorage")


def uri_to_path(uri):
    """Convert a VS Code file URI into a Windows path."""
    parsed = urlparse(uri)

    path = unquote(parsed.path)

    # Remove leading slash before Windows drive letter
    if len(path) >= 3 and path[0] == "/" and path[2] == ":":
        path = path[1:]

    return os.path.normpath(path.replace("/", "\\"))


def get_workspace_paths():
    """Read workspace paths from VS Code metadata."""
    paths = {}

    for file in glob.glob(os.path.join(WORKSPACE_DIR, "*", "workspace.json")):
        try:
            with open(file, "r", encoding="utf-8") as f:
                data = json.load(f)

            uri = data.get("folder")

            if uri:
                path = uri_to_path(uri)
                name = os.path.basename(path)

                paths.setdefault(name.lower(), set()).add(path)

        except (OSError, json.JSONDecodeError):
            continue

    return paths


def get_open_vscode_windows():
    """Get currently visible VS Code windows."""
    windows = []

    def callback(hwnd, _):
        if not win32gui.IsWindowVisible(hwnd):
            return

        title = win32gui.GetWindowText(hwnd)

        if not title or "Visual Studio Code" not in title:
            return

        _, pid = win32process.GetWindowThreadProcessId(hwnd)

        # Remove the VS Code title suffix
        workspace_name = (
            title.replace(" - Visual Studio Code", "").split(" - ")[-1].strip()
        )

        windows.append(
            {"hwnd": hwnd, "pid": pid, "title": title, "workspace": workspace_name}
        )

    win32gui.EnumWindows(callback, None)

    return windows


# Get workspace metadata and currently open windows
def get_active_workspaces():
    workspace_paths = get_workspace_paths()
    open_windows = get_open_vscode_windows()
    workspaces = []
    for window in open_windows:
        name = window["workspace"].lower()
        candidates = workspace_paths.get(name, set())
        workspaces.append(next(iter(candidates)))
    return workspaces
