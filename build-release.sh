#!/bin/sh
# Packs the release asset (files at the archive top level, as RecompLauncher expects).
# Upload it, and recomplauncher.json, to a GitHub release.
set -e
v=${1:?usage: build-release.sh 1.0.0}
cd "$(dirname "$0")"
n=AkaRedux-v$v-Linux-x64
rm -rf "/tmp/$n" && mkdir "/tmp/$n"
cp -r akaredux play.sh play.py lib patches recomplauncher.json "/tmp/$n/"
find "/tmp/$n" -name __pycache__ -prune -exec rm -rf {} +
tar -C "/tmp/$n" -czf "$n.tar.gz" .
echo "built $n.tar.gz"
