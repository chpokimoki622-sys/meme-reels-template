# Мем-бот для Instagram Reels

Берёт залетевшие мем-ролики в кружке (от 30 тыс. просмотров) у авторских аккаунтов Instagram, проверяет их ИИ
на запрещёнку, вырезает кружок, ставит его на свой фон в стиле Minecraft с баннером Playerok и публикует —
10 роликов в день. Работает на GitHub Actions: компьютер включённым держать не нужно.

## Что где
- `config.yaml` — имя канала, источники (`ig_accounts`), порог просмотров, подписи к роликам.
- `backgrounds/` — фоны, `brand/cover.jpg` — обложка на каждом ролике, `brand/avatar*.jpg` — аватарки для профиля.
- Секрет GitHub **BOT_CONFIG** (Settings → Secrets and variables → Actions) — ключи, по строке:
  ```
  instagram_user_id: "ID аккаунта Instagram"
  instagram_token: долгосрочный ключ из Graph API Explorer («Продлить маркер доступа»)
  gemini_api_key: "ключ с aistudio.google.com"
  telegram_token: "ключ бота от @BotFather"   # необязательно — для уведомлений
  telegram_chat: "ваш chat id"                 # необязательно
  ```
- `state.json` — что уже опубликовано (бот дописывает сам).

## Запуск
- Actions → **run** → Run workflow — запуск вручную; дальше по расписанию 10 раз в день.
- Actions → **check** → Run workflow — проверка ключа и источников (впишите ники через пробел).

Репозиторий должен быть **открытым** (Public): тогда минуты GitHub Actions бесплатные.
Ключей в файлах репозитория нет — только в секрете.
