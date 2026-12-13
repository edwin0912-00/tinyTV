"""Locate user-installed media tools, including when launched with a minimal PATH."""
import os
import shutil


def tool(name):
    for directory in ("~/tinyTV/tools/bin", None, "/opt/homebrew/bin", "/usr/local/bin"):
        path = shutil.which(name, path=os.path.expanduser(directory) if directory else None)
        if path:
            return path
    raise FileNotFoundError(f"Install {name} on the core Mac")
