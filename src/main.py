import os
from dotenv import load_dotenv
import time
import requests

# APIのエンドポイント（URL）を定義
url = "https://map.yahooapis.jp/weather/V1/place?coordinates=139.732293,35.663613&output=json&appid="

# .envファイルを読み込む
load_dotenv()

# 環境変数を取得する
app_id = os.getenv("Yahoo_API_KEY")

# API取得のURLを完成させる
url = url + app_id

# APIリクエストを送信し、レスポンスを処理,最大3回までリトライ
for i in range(3):
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        print("APIリクエスト成功")
        print(data)
        break
    else:
        print(f"APIリクエスト失敗回{i+1}目 :{response.status_code}")
        time.sleep(300)

