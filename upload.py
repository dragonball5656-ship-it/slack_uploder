import os

from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from dotenv import load_dotenv

load_dotenv()

SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN")

client = WebClient(token=SLACK_BOT_TOKEN)

def send_message(channel, text):
    try:
        response = client.chat_postMessage(
            channel=channel,
            text=text
        )

        print("メッセージ送信成功")
        print("timestamp:", response["ts"])

    except SlackApiError as e:
        print("エラー:", e.response["error"])
channels = client.conversations_list()

for channel in channels["channels"]:
    print(channel["name"], channel["id"])

if __name__ == "__main__":
    send_message(
        "C0B4QSRMC79",
        "こんにちは！PythonからSlack APIで投稿しました。"
    )