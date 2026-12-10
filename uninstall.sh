#!/usr/bin/env bash
set -euo pipefail
[[ $# -eq 0 && $EUID -ne 0 ]] || {
    printf 'Запустите bash uninstall.sh от обычного пользователя, без sudo.\n' >&2; exit 1;
}
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
launcher="${XDG_DATA_HOME:-"$HOME/.local/share"}/applications/codeburn-desktop-ru.desktop"
if [[ -e "$launcher" || -L "$launcher" ]]; then
    [[ -f "$launcher" && ! -L "$launcher" ]] &&
        grep -Fxq 'X-CodeBurn-RU-Managed=true' "$launcher" || {
        printf 'Не трогаем чужой ярлык: %s\n' "$launcher" >&2; exit 1;
    }
fi
sudo -- bash "$root/root-install.sh" uninstall
if [[ -f "$launcher" ]]; then rm -- "$launcher"; fi
printf 'Русская копия удалена. Официальное приложение, настройки, история и MCP сохранены.\n'
