import os
import requests

CWA_KEY = os.environ["CWA_API_KEY"]
NTFY_TOPIC = os.environ["NTFY_TOPIC"]

CITY = "雲林縣"

# 取得氣象資料
url = (
    "https://opendata.cwa.gov.tw"
    "/api/v1/rest/datastore/F-C0032-001"
)

response = requests.get(
    url,
    params={
        "Authorization": CWA_KEY,
        "locationName": CITY
    },
    timeout=30
)
response.raise_for_status()

location = response.json()["records"]["location"][0]

# 解析最近一個預報時段
weather = {
    e["elementName"]:
    e["time"][0]["parameter"]["parameterName"]
    for e in location["weatherElement"]
}

# 組合通知內容
message = (
    f"早安！{CITY}天氣提醒\n"
    f"🌡️ 氣溫：{weather['MinT']}–{weather['MaxT']}°C\n"
    f"🌤️ 天氣：{weather['Wx']}\n"
    f"☔ 降雨機率：{weather['PoP']}%\n"
    "祝你今天順心愉快！"
)

# 發送手機推播
response = requests.post(
    "https://ntfy.sh",
    json={
        "topic": NTFY_TOPIC,
        "title": "每日天氣助理",
        "message": message
    },
    timeout=30
)

response.raise_for_status()
print("天氣通知發送成功")
