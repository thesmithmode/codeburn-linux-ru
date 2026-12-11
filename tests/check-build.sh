#!/usr/bin/env bash
set -euo pipefail
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
for script in install.sh uninstall.sh root-install.sh; do bash -n "$root/$script"; done
python3 "$root/build.py" --source "${1:-/opt/CodeBurn/resources/app.asar}" --output "$work/app.asar"
printf '%s  %s\n' 09e31bb4c4e58f9788c114f7136a7ceaf1294403dada40f25cb8046c93bc8698 "$work/app.asar" | sha256sum -c
printf 'unsupported\n' > "$work/foreign.asar"
if python3 "$root/build.py" --source "$work/foreign.asar" --output "$work/rejected.asar"; then
    printf 'Принят неподдерживаемый архив.\n' >&2; exit 1
fi
[[ ! -e "$work/rejected.asar" ]]
python3 "$root/compare-catalog.py" --help >/dev/null
