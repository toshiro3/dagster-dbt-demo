# dagster-dbt-demo

Dagsterとdbtを連携させる検証用プロジェクトです。

`dagster-dbt`パッケージを使用して、dbtモデルをDagster Assetsとして管理する方法を検証しています。

## 検証内容

- dbtモデルのDagster Asset化
- Lineage（依存関係）の可視化
- dbt testのDagsterからの実行
- 部分実行（特定モデルのみの実行）

## 前提条件

- Docker
- Docker Compose

## セットアップ

### 1. リポジトリのクローン

```bash
git clone https://github.com/toshiro3/dagster-dbt-demo.git
cd dagster-dbt-demo
```

### 2. 環境変数の設定

```bash
cp .env.example .env
```

### 3. ビルド

```bash
docker compose build
```

### 4. 起動

```bash
docker compose up
```

http://localhost:3000 でDagster UIにアクセスできます。

## 使い方

### dbtモデルの実行

1. Dagster UIで「Jobs」→「dbt_job」→「Launchpad」→「Launch Run」

### 部分実行

1. 「Catalog」または「Lineage」画面でAssetを選択
2. 「Materialize selected」をクリック

## プロジェクト構成

```
dagster-dbt-demo/
├── docker/
│   └── dagster/
│       └── Dockerfile
├── dagster_project/
│   ├── __init__.py
│   ├── assets.py
│   ├── definitions.py
│   └── project.py
├── dbt_project/
│   ├── models/
│   │   ├── staging/
│   │   └── marts/
│   ├── seeds/
│   ├── dbt_project.yml
│   └── profiles.yml
├── docker-compose.yml
├── pyproject.toml
├── requirements.txt
└── .env.example
```

## 検証環境

| ツール | バージョン |
|--------|-----------|
| Python | 3.13 |
| Dagster | 1.12.13 |
| dagster-dbt | 0.28.13 |
| dbt-core | 1.11.2 |
| dbt-postgres | 1.10.0 |
| PostgreSQL | 17 |

## 関連記事

- [dagster-dbtでDagsterとdbtを連携させてみた](https://zenn.dev/toshiro3/articles/dagster-dbt-integration)

### Dagster入門シリーズ

- [Dagster入門 - Docker Composeで始めるデータパイプライン](https://zenn.dev/toshiro3/articles/dagster-introduction)
- [Dagster入門② - ResourceとScheduleで実用的なパイプラインへ](https://zenn.dev/toshiro3/articles/dagster-resource-schedule)
- [Dagster入門③ - Partitionでデータを分割管理する](https://zenn.dev/toshiro3/articles/dagster-partition)

## ライセンス

MIT
