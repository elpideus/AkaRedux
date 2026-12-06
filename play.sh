#!/bin/sh
d=$(dirname "$(readlink -f "$0")")
exec python3 -I "$d/play.py" "$@"
