"""Check (Actions, run by hand): is the Instagram key working, and which source accounts the bot can use.
Prints no keys: the repository and its logs are public."""
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from memebot.common import load_config  # noqa: E402

G = "https://graph.facebook.com/v27.0"
cfg = load_config()
tok, ig = cfg.instagram_token, str(cfg.instagram_user_id or "")


def api(path, **params):
    params["access_token"] = tok
    with urllib.request.urlopen(f"{G}/{path}?" + urllib.parse.urlencode(params), timeout=60) as r:
        return json.load(r)


if not tok or not ig:
    sys.exit("В секрете BOT_CONFIG нет instagram_token или instagram_user_id")
try:
    me = api(ig, fields="username,followers_count,media_count")
    print(f"Ключ работает: @{me.get('username')}, подписчиков {me.get('followers_count')}, публикаций {me.get('media_count')}")
except urllib.error.HTTPError as e:
    sys.exit(f"Ключ не работает: {e.code} {e.read().decode('utf-8', 'ignore')[:300].replace(tok, '***')}")
print(f"Gemini: {'есть' if cfg.gemini_api_key else 'НЕТ — без него бот ничего не публикует'}; "
      f"Telegram: {'есть' if cfg.telegram_token and cfg.telegram_chat else 'нет (уведомлений не будет)'}")

for u in sys.argv[1:]:
    u = u.strip().lstrip("@").strip("/").split("/")[-1]
    if not u:
        continue
    views, after = [], None
    try:
        for _ in range(6):
            media = f"media.after({after}).limit(50)" if after else "media.limit(50)"
            d = api(ig, fields=f"business_discovery.username({u}){{followers_count,{media}{{media_type,view_count}}}}")
            m = d["business_discovery"].get("media", {})
            views += [x.get("view_count") or 0 for x in m.get("data", []) if x.get("media_type") == "VIDEO"]
            after = m.get("paging", {}).get("cursors", {}).get("after")
            if not after or not m.get("data"):
                break
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "ignore")
        why = "личный аккаунт — API его не видит, не подходит" if "2207013" in body or "110" in body else body[:150]
        print(f"✗ @{u}: {why}")
        continue
    hits = sum(v >= int(cfg.min_views or 0) for v in views)
    print(f"{'✓' if hits else '·'} @{u}: видео {len(views)}, от {cfg.min_views} просмотров — {hits}, лучший {max(views or [0])}")
