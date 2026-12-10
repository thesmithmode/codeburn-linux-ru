#!/usr/bin/env bash
set -euo pipefail
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
for script in install.sh uninstall.sh root-install.sh; do bash -n "$root/$script"; done
python3 "$root/build.py" --source "${1:-/opt/CodeBurn/resources/app.asar}" --output "$work/app.asar"
printf '%s  %s\n' 1f9464f8866f265c8b5edcec69ba884fd7f0339e583d944611a222cf7fc83995 "$work/app.asar" | sha256sum -c
printf 'unsupported\n' > "$work/foreign.asar"
if python3 "$root/build.py" --source "$work/foreign.asar" --output "$work/rejected.asar"; then
    printf 'Принят неподдерживаемый архив.\n' >&2; exit 1
fi
[[ ! -e "$work/rejected.asar" ]]
python3 "$root/compare-catalog.py" --help >/dev/null
