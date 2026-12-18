#!/usr/bin/env bash
# Setup for Linux (also works in Git Bash on Windows)
set -e
cd "$(dirname "$0")"

PY=""
for p in python3 python; do
    if "$p" -c 'import sys; sys.exit(sys.version_info < (3, 7))' 2>/dev/null; then
        PY="$p"
        break
    fi
done
if [ -z "$PY" ]; then
    echo "Python 3.7 or newer is required."
    exit 1
fi

"$PY" mailchecker.py --setup
echo
echo "Done. Run it with: $PY mailchecker.py"
