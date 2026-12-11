#!/usr/bin/env bash
# Build locally before requesting elevation.
set -euo pipefail

root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
launcher_dir=${XDG_DATA_HOME:-"$HOME/.local/share"}/applications
launcher="$launcher_dir/codeburn-desktop-ru.desktop"
marker='X-CodeBurn-RU-Managed=true'
check=false

case "${1:-}" in
    '') ;;
    --check) check=true ;;
    *) printf 'Использование: bash install.sh [--check]\n' >&2; exit 2 ;;
esac
[[ $# -le 1 && $EUID -ne 0 ]] || {
    printf 'Запустите скрипт от обычного пользователя, без sudo.\n' >&2; exit 1;
}
[[ "$(dpkg-query -W -f='${Version}' codeburn-desktop 2>/dev/null)" == 0.9.28 &&
   "$(dpkg --print-architecture)" == amd64 ]] || {
    printf 'Нужен официальный пакет CodeBurn Desktop 0.9.28 для Linux amd64 (.deb).\n' >&2; exit 1;
}
if [[ -e "$launcher" || -L "$launcher" ]]; then
    [[ -f "$launcher" && ! -L "$launcher" ]] && grep -Fxq "$marker" "$launcher" || {
        printf 'Не трогаем чужой ярлык: %s\n' "$launcher" >&2; exit 1;
    }
fi
temp=$(mktemp -d)
trap 'rm -rf -- "$temp"' EXIT
python3 "$root/build.py" --output "$temp/app.asar"
printf '%s  %s\n' '09e31bb4c4e58f9788c114f7136a7ceaf1294403dada40f25cb8046c93bc8698' "$temp/app.asar" |
    sha256sum --check --status
if $check; then
    printf 'Проверка пройдена. Ничего не установлено.\n'
    exit 0
fi
cat > "$temp/codeburn-desktop-ru.desktop" <<DESKTOP
[Desktop Entry]
Type=Application
Name=CodeBurn (русский)
Name[en]=CodeBurn (Russian)
Comment=Неофициальная русская версия CodeBurn Desktop
Exec=/opt/codeburn-desktop-ru/codeburn %U
TryExec=/opt/codeburn-desktop-ru/codeburn
Icon=codeburn
StartupWMClass=codeburn-desktop
Terminal=false
Categories=Development;
$marker
DESKTOP
if command -v desktop-file-validate >/dev/null; then
    desktop-file-validate "$temp/codeburn-desktop-ru.desktop"
fi
mkdir -p -- "$launcher_dir"
sudo -- bash "$root/root-install.sh" install "$temp/app.asar"
install -m 0644 "$temp/codeburn-desktop-ru.desktop" "$launcher"
printf 'Готово. Закройте обычный CodeBurn и откройте «CodeBurn (русский)» из меню.\n'
