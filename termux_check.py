#!/usr/bin/env python3
"""Offline Android/Termux readiness check. No credentials or remote requests."""
import os
import platform
import shutil
import ssl
import subprocess
import sys


def prop(name):
    try:
        result = subprocess.run(
            ["getprop", name], capture_output=True, text=True, timeout=3
        )
        return result.stdout.strip() if result.returncode == 0 else ""
    except (OSError, subprocess.TimeoutExpired):
        return ""


def main():
    prefix = os.environ.get("PREFIX", "")
    termux = bool(os.environ.get("TERMUX_VERSION")) or "com.termux" in prefix
    print("Termux:", "detected" if termux else "not detected")
    print("Python:", platform.python_version())
    print("Architecture:", platform.machine())
    print("Host Android version:", prop("ro.build.version.release") or "unknown")
    print("Host manufacturer:", prop("ro.product.manufacturer") or "unknown")
    print("Host model:", prop("ro.product.model") or "unknown")
    print("TLS:", ssl.OPENSSL_VERSION)
    paths = ssl.get_default_verify_paths()
    print("CA file:", "available" if paths.cafile and os.path.isfile(paths.cafile) else "not found")
    for command in ("git", "adb", "fastboot"):
        print(f"{command}: {'available' if shutil.which(command) else 'not installed'}")
    print("This checks the Termux host only, not a connected target.")
    print("For Xiaomi unlock authorization, use the official Xiaomi Community / Mi Unlock workflow.")
    return 0 if termux else 1


if __name__ == "__main__":
    sys.exit(main())
