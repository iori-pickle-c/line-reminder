import os
import sys
import requests
from datetime import date, datetime, timezone, timedelta

GROUP_ID = "C5b11da4aaeea90a5e7e610266c76f90a"
TOKEN = os.environ["LINE_TOKEN"]
BASE_DATE = date(2026, 12, 2)
INTERVAL = 15
WEEKDAYS_JA = ["月", "火", "水", "木", "金", "土", "日"]

JST = timezone(timedelta(hours=9))
today = datetime.now(JST).date()

def is_meeting_day(d: date) -> bool:
    return (d - BASE_DATE).days % INTERVAL == 0

def next_meeting(d: date) -> date:
    n = (d - BASE_DATE).days // INTERVAL + 1
    return BASE_DATE + timedelta(days=n * INTERVAL)

def format_date(d: date) -> str:
    wd = WEEKDAYS_JA[d.weekday()]
    return f"{d.month}月{d.day}日（{wd}）"

def send(message: str):
    res = requests.post(
        "https://api.line.me/v2/bot/message/push",
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json",
        },
        json={
            "to": GROUP_ID,
            "messages": [{"type": "text", "text": message}],
        },
    )
    print(f"送信: {res.status_code}")

mode = sys.argv[1]  # morning / premtg / postmtg

if not is_meeting_day(today):
    print(f"{today} は定例日ではありません")
    sys.exit(0)

ZOOM_URL = "https://us06web.zoom.us/j/89839233684?pwd=fXOMpwRwNPO0wmmU18IXq11jBnC6Hj.1"

if mode == "morning":
    send(f"今日21:00から定例MTGです。\nよろしくお願いします！\n\n🔗 {ZOOM_URL}")
elif mode == "premtg":
    send(f"この後21:00より定例MTGを開始します！\n\n🔗 {ZOOM_URL}")
elif mode == "postmtg":
    nxt = next_meeting(today)
    send(f"お疲れ様でした！\n次回の定例は {format_date(nxt)} 21:00 です。\n\n🔗 {ZOOM_URL}")
