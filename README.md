# CodeBurn Linux RU — русификация CodeBurn для Linux Mint

**Только Linux.** Неофициальная русификация CodeBurn Desktop 0.9.28 для пакета `.deb` (amd64). Переводит меню, настройки, графики, разделы статистики и основные подсказки для Codex и других инструментов. Некоторые подробные сообщения движка пока остаются на английском.

[Скачать русификатор](https://github.com/thesmithmode/codeburn-linux-ru/releases/tag/v0.9.28-ru.1) · [Оригинальный CodeBurn](https://github.com/getagentseal/codeburn/releases/tag/desktop-v0.9.28) · [Сообщить о неточном переводе](https://github.com/thesmithmode/codeburn-linux-ru/issues/new)

## Установка русского языка

Нужны официальный **CodeBurn Desktop 0.9.28** в формате **.deb для Linux amd64**, Python 3 и доступ к `sudo`. Проверено на Linux Mint с Cinnamon. AppImage, Flatpak, Windows, macOS и другие версии не поддерживаются.

1. Скачайте и распакуйте архив исходников из [релиза русификатора](https://github.com/thesmithmode/codeburn-linux-ru/releases/tag/v0.9.28-ru.1).
2. В распакованной папке запустите:

   ```bash
   bash install.sh
   ```

3. Закройте уже запущенный CodeBurn. В меню приложений откройте **CodeBurn (русский)**. Если ранее в CodeBurn был явно выбран английский, в настройках выберите **Русский**.

Команда `bash install.sh --check` проверит совместимость без установки и без `sudo`. При несовпадении версии или контрольной суммы установщик остановится. Запускаемая сборка готовится из официального пакета на вашем компьютере. Скрипту не нужны сеть, ключи API или доступ к журналам сессий.

## Обновление и удаление

Русская копия живёт отдельно от официальной в `/opt/codeburn-desktop-ru`. Перезагрузка и обновление официального пакета её не стирают. Русская копия при этом **остаётся на версии 0.9.28**, пока перевод не будет перенесён на новый выпуск. Обе копии используют один профиль CodeBurn, поэтому не запускайте их одновременно. Установка не меняет MCP, историю или пользовательские настройки.

Чтобы удалить пакет перевода, закройте русский CodeBurn и выполните `bash uninstall.sh` из той же папки. Скрипт уберёт только управляемую копию, её профиль AppArmor при наличии и ярлык текущего пользователя. Официальное приложение и данные сохранятся.

## Попросить AI-агента об установке

> Поставь русификатор CodeBurn Desktop из релиза этого репозитория. Сначала выполни проверку совместимости через `bash install.sh --check`. Если проверка прошла, установи перевод по README и проверь, что открывается «CodeBurn (русский)». Не меняй официальный пакет, MCP и историю сессий.

## English summary

Unofficial **Russian language pack / Russian localization for CodeBurn Desktop 0.9.28**, tested on Linux Mint Cinnamon (official Linux amd64 DEB only). The version- and checksum-checked installer builds a separate desktop app locally from the official package. It does not collect usage data or modify MCP. Run `bash install.sh --check` first, `bash install.sh` to install, and `bash uninstall.sh` to remove.

## Разработка перевода и лицензия

- `ru.json` — черновой русский каталог. `polish.py` — вычитанные формулировки и правки вёрстки. `display-ru.js` — локализация отдельных динамических подписей.
- `python3 build.py --catalog` выводит итоговый русский каталог. `python3 compare-catalog.py new-en.json` показывает новые, изменённые и удалённые строки для переноса на новую версию. Патч сборки привязан к конкретному выпуску.
- `bash tests/check-build.sh` проверяет воспроизводимость по контрольной сумме и отказ для неподдерживаемого архива. Тест принимает путь к официальному `app.asar` первым аргументом.
- [MIT](LICENSE). Оригинальный CodeBurn — © 2026 AgentSeal. Сохранены [уведомления о сторонних компонентах](THIRD_PARTY_NOTICES.md). Это независимый проект, не официальный релиз AgentSeal.
