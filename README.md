# python_docker_template

このリポジトリは、Dockerを使ってPythonスクリプトを実行するための開発用テンプレートです。
ソースコードはコンテナにコピーせずボリュームマウント（`.:/app`）しているため、ローカルでの編集が即座に反映されます。

## ディレクトリ構成

```text
.
├── .dockerignore
├── .gitignore
├── Dockerfile
├── README.md
├── docker-compose.yml
├── requirements.txt
├── output/          # 実行結果の出力先（自動生成・Git除外）
└── main.py
```

## 実行方法

### 1. Dockerのインストール
- [Docker公式サイト](https://docs.docker.com/get-docker/) からDockerをインストールしてください。
- Docker Compose（`docker compose` コマンド）はDocker Desktop等に同梱されています。

### 2. イメージのビルド

```sh
docker compose build
```

### 3. スクリプトの実行（推奨）

`docker compose run --rm` を使うと、実行後にコンテナが自動削除されます（`docker compose run` はデフォルトで対話モードが有効なため `-it` は不要です）。

```sh
# 引数を渡して実行する例（90度をラジアンに変換）
docker compose run --rm python3 python main.py 90

# コンテナ内でシェルを開く場合
docker compose run --rm python3 bash
```

### 4. コンテナを起動したまま作業する場合

```sh
# バックグラウンドでコンテナを起動
docker compose up -d

# 起動中のコンテナ内でコマンドを実行
docker compose exec python3 python main.py 90
docker compose exec python3 bash
```

### 5. コンテナの停止

```sh
# コンテナを停止・削除
docker compose down

# 孤立したコンテナも含めてすべて停止・削除
docker compose down --remove-orphans
```

## ファイル説明
- `Dockerfile`: Python環境と `requirements.txt` の依存ライブラリを構築するイメージ定義ファイル
- `docker-compose.yml`: ボリュームマウントや作業ディレクトリを管理するComposeファイル
- `requirements.txt`: 追加するPythonパッケージを記載するファイル
- `main.py`: 実行するサンプルPythonスクリプト
- `.gitignore` / `.dockerignore`: Git管理およびDockerビルドコンテキストから不要ファイルを除外する設定
