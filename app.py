import json
from datetime import datetime, timedelta
from telethon import TelegramClient
from collections import defaultdict
import pytz


API_ID = 26856964
API_HASH = "ba34c07e9625e2e7ae5c533cf29624df"

client = TelegramClient('session', API_ID, API_HASH)


async def analyze_group(group_link):
    timezone = pytz.timezone("Asia/Tashkent")
    now = datetime.now(timezone)
    week_ago = now - timedelta(days=7)

    print("Анализируем группу:", group_link)
    result = {"timezone": "Asia/Tashkent", "days": []}
    days_data = defaultdict(lambda: defaultdict(lambda: {"messages": 0, "users": set()}))

    async for msg in client.iter_messages(group_link, offset_date=week_ago):
        if not msg.date:
            continue
        local_date = msg.date.astimezone(timezone).date().isoformat()
        topic = msg.reply_to and f"Reply to {msg.reply_to.reply_to_msg_id}" or "General"
        user = msg.sender_id
        days_data[local_date][topic]["messages"] += 1
        days_data[local_date][topic]["users"].add(user)

    for date, threads in sorted(days_data.items()):
        result["days"].append({
            "date": date,
            "threads": [
                {"topic": topic, "messages": data["messages"], "users": len(data["users"])}
                for topic, data in threads.items()
            ]
        })

    print(json.dumps(result, ensure_ascii=False, indent=2))
    with open("report.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print("Отчeт сохранeн в report.json")


async def main():
    await client.start()
    await analyze_group("https://t.me/simcard_uzz")

with client:
    client.loop.run_until_complete(main())

