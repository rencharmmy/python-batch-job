# python-batch-job

## 概要

Yahoo気象情報APIからデータを取得し、CSVファイルに出力するPythonバッチ処理である  
Linuxサーバー上でcronによる定期実行を前提としている

## 1. 実行環境
- Linuxサーバー上で稼働（cronによる定期実行 毎日AM7:00）
- Python 3.9 以上を使用
- 仮想環境(Codespacesのコンテナ環境)でライブラリを管理

## 2. 入力
- Yahoo気象情報API  
https://developer.yahoo.co.jp/webapi/map/openlocalplatform/v1/weather.html
- JSON形式でレスポンスを受け取る  
output=json
- 取得する緯度経度は「六本木」とする  
coordinates=139.732293,35.663613
- APIの実行にはClient ID(アプリケーションID)が必要なため取得すること(取得方法は割愛)

## 3. 出力
- CSVファイル(日時のファイル名)への書き込み
- ファイル名: output_YYYY-MM-DD.csv
- 保存先: `data/`
- オープンAPIから取得したJSON形式のデータを「,」(カンマ区切り)ですべて出力

## 4. 処理内容
### 4-1. APIにリクエストを送信し、jsonでデータを取得する
- APIキー(Client ID)は.envファイルより取得する
- APIのステータスコードが失敗(200以外)の場合はリトライを行う  
・リトライは5分待機、最大3回

### 4-2. 取得した内容をCSVファイルとして保存
- 保存先: `data/`
- ファイル名: `output_YYYY-MM-DD.csv`
- 同日日付にAPIが実行された場合はcsvファイルを上書きする

### 4-3. ログ出力
- 保存先: `logs/python-bacth-job.log`
- 成功・失敗をINFO/ERRORレベルで記録

### 4-4. 冪等性の担保
- 同じ日付のデータは上書き保存（重複ファイルを生成しない）