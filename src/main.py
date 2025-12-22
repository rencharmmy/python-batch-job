import os
from dotenv import load_dotenv
import time
import requests

# 調査エリアを定義
area = "六本木"
coordinates = "139.732293,35.663613"

# .envファイルを読み込む
load_dotenv()

# 環境変数を取得する
app_id = os.getenv("Yahoo_API_KEY")

# APIのエンドポイント（URL）をClientIDを追加して定義
url = "https://map.yahooapis.jp/weather/V1/place?coordinates=" + coordinates + "&output=json&appid=" + app_id

# APIリクエストを送信し、レスポンスを処理,最大3回までリトライ
for i in range(3):
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json() # レスポンスをJSON形式で取得

        try:
            date = data['Feature'][0]['Property']['WeatherList']['Weather'][0]['Date']
            weather = data['Feature'][0]['Property']['WeatherList']['Weather'][0]['Rainfall']
        except (KeyError, IndexError, TypeError):
            date = None
            weather = None

        result = {'date': date, 'weather': weather}

        # date が取得できない場合はエラー表示してリトライ（または終了）
        if not result.get('date'):
            print("エラー: レスポンスに日付が含まれていません")
            # 必要ならここで break して処理を止める代わりに continue でリトライできます
            continue

        # 表示用に日付と時間のフォーマットを分割（YYYYMMDDHHMM）
        s = result.get('date', '')
        yyyy = s[0:4]
        mm   = s[4:6]
        dd   = s[6:8]
        HH   = s[8:10]
        MM   = s[10:12]

        # 必要な情報を抽出して表示
        print("APIリクエスト成功")
        print(f"{yyyy}年{mm}月{dd}日{HH}時{MM}分現在の{area}の天気予想,現在降水強度は{result['weather']}です")
        break
    else:
        print(f"APIリクエスト失敗回{i+1}目 :{response.status_code}")
        time.sleep(300)

