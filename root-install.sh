#!/usr/bin/env bash
# Install or remove the root-owned copy. Called by the desktop-user scripts.
set -euo pipefail

target=/opt/codeburn-desktop-ru
profile=/etc/apparmor.d/codeburn-desktop-ru
marker=.codeburn-ru-managed
signature='codeburn-desktop-ru/v1'
app_version=0.9.28
translated_asar_sha=1f9464f8866f265c8b5edcec69ba884fd7f0339e583d944611a222cf7fc83995
official_asar_sha=66c2806e149df616923e620b81f357ddf38fe8d6d33fee29aa68f7833a454f47

die() { printf '%s\n' "$*" >&2; exit 1; }
is_managed() {
    [[ -d "$target" && ! -L "$target" &&
       -f "$target/$marker" && ! -L "$target/$marker" &&
       $(cat "$target/$marker") == "$signature" ]]
}
profile_managed() {
    [[ -f "$profile" && ! -L "$profile" ]] &&
        grep -Fxq "# $signature" "$profile"
}
apparmor_enabled() {
    [[ $(cat /sys/module/apparmor/parameters/enabled 2>/dev/null || true) == Y ]]
}
[[ $EUID -eq 0 ]] || die 'Этот скрипт вызывается через sudo из install.sh или uninstall.sh.'

exec 9>/run/lock/codeburn-desktop-ru.lock
flock 9

case "${1:-}" in
install)
    [[ $# -eq 2 ]] || die 'Не указан русский архив.'
    archive=$2
    [[ -f "$archive" && ! -L "$archive" ]] || die 'Русский архив отсутствует.'
    printf '%s  %s\n' "$translated_asar_sha" "$archive" | sha256sum --check --status ||
        die 'Русский архив не совпадает с проверенным.'
    [[ "$(dpkg-query -W -f='${Version}' codeburn-desktop 2>/dev/null)" == "$app_version" &&
       "$(dpkg --print-architecture)" == amd64 ]] || die 'Нужен официальный пакет codeburn-desktop 0.9.28 для amd64.'
    printf '%s  %s\n' "$official_asar_sha" /opt/CodeBurn/resources/app.asar | sha256sum --check --status ||
        die 'Оригинальный архив не совпадает с проверенным.'
    if [[ -e "$target" || -L "$target" ]]; then
        is_managed || die "Не трогаем чужой каталог $target."
        cmp -s "$archive" "$target/resources/app.asar" ||
            die 'Установлена другая сборка русификатора. Сначала запустите uninstall.sh.'
        exit 0
    fi
    if [[ -e "$profile" || -L "$profile" ]]; then
        die "Путь $profile уже занят. Не перезаписываем профиль."
    fi
    stage=$(mktemp -d /opt/.codeburn-desktop-ru.XXXXXXXX)
    committed=no
    rollback() {
        rm -rf -- "$stage"
        if [[ $committed == no ]] && profile_managed; then
            if apparmor_enabled; then apparmor_parser -R "$profile" || true; fi
            rm -f -- "$profile"
        fi
    }
    trap rollback EXIT
    chmod 0755 "$stage"
    cp -a -- /opt/CodeBurn/. "$stage/"
    chmod -R go-w "$stage"
    install -m 0644 "$archive" "$stage/resources/app.asar"
    printf '%s\n' "$signature" > "$stage/$marker"
    if apparmor_enabled; then
        command -v apparmor_parser >/dev/null || die 'AppArmor активен, но apparmor_parser не найден.'
        (umask 022; set -o noclobber; cat > "$profile" <<PROFILE
# $signature
abi <abi/4.0>,
include <tunables/global>
profile "codeburn-desktop-ru" "$target/codeburn" flags=(unconfined) {
  userns,
}
PROFILE
        )
        apparmor_parser -r "$profile"
    fi
    mv -T -- "$stage" "$target"
    committed=yes
    ;;
uninstall)
    [[ $# -eq 1 ]] || die 'Лишние аргументы.'
    if [[ -e "$target" || -L "$target" ]]; then
        is_managed || die "Не трогаем чужой каталог $target."
        if pgrep -f "^$target/codeburn( |$)" >/dev/null; then
            die 'Закройте русскую копию CodeBurn перед удалением.'
        fi
    fi
    if [[ -e "$profile" || -L "$profile" ]]; then
        profile_managed || die "Не трогаем чужой профиль $profile."
        if apparmor_enabled; then apparmor_parser -R "$profile"; fi
        rm -f -- "$profile"
    fi
    if is_managed; then rm -rf -- "$target"; fi
    ;;
*) die 'Ожидалось install или uninstall.' ;;
esac
