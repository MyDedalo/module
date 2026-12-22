"""Is my add-on right? Run it in this folder:  python3 check.py   (on Windows: python check.py)

It fetches MyDedalo's own check, the one the marketplace makes when an entry is added, and runs it here. Nothing of yours
is sent anywhere. Without a connection it uses the copy from last time.

  python3 check.py         what is wrong, or "Good"
  python3 check.py show    a module's whole manifest, to give to your AI

You need Python 3.10 or newer, and nothing else. There is no need to change this file.
"""

import http.client
import io
import os
import subprocess
import sys
import urllib.request
import zipfile
from pathlib import Path

ADDRESS = "https://raw.githubusercontent.com/MyDedalo/marketplace/main/mydedalo-check.pyz"
HERE = Path(__file__).resolve().parent
KEPT = HERE / ".mydedalo-check.pyz"
MOST = 5_000_000


def fetch() -> Path:
    given = os.environ.get("MYDEDALO_CHECK")  # a file of your own, for those who work on the check itself
    if given:
        return Path(given)
    try:
        with urllib.request.urlopen(ADDRESS, timeout=20) as answer:
            data = answer.read(MOST)
        if not zipfile.is_zipfile(io.BytesIO(data)):
            raise OSError("this is not the check")
        KEPT.write_bytes(data)
    except (OSError, http.client.HTTPException) as error:
        if not KEPT.exists():
            sys.exit(f"The check could not be fetched ({error}). Are you online? Try again later, or let GitHub check it: "
                     "it does so each time you save a change there.")
        print("The newest check could not be fetched. Using the one from last time.", file=sys.stderr)
    return KEPT


def main() -> int:
    if sys.version_info < (3, 10):
        sys.exit("This needs Python 3.10 or newer: https://www.python.org/downloads/")
    if sys.argv[1:] not in ([], ["show"]):
        sys.exit("Use: python3 check.py, or python3 check.py show")
    return subprocess.run([sys.executable, "-I", str(fetch()), sys.argv[1] if sys.argv[1:] else "check", str(HERE)]).returncode


if __name__ == "__main__":
    sys.exit(main())
