# Faker デモ（data/base.csv -> results/output.csv）

このプロジェクトは、`data/base.csv` を入力にして、個人情報カラムを Faker で置き換えた `results/output.csv` を作るデモです。

## 概要

- 入力: `data/base.csv`
- 出力: `results/output.csv`
- スクリプト: `generate_demo.py`
- 生成行数の目安: 100行（引数で変更可能）

## CSV カラム

想定カラムは以下です。

- `id`
- `customer_id`
- `name`
- `email`
- `phone`
- `tel_no`
- `address`

`results/output.csv` では `id` と `customer_id` を保持し、`name` / `email` / `phone` / `tel_no` / `address` を Faker で再生成します。

## セットアップ（PowerShell）

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
```

## 実行方法

### 1) 既存の `data/base.csv` を Faker 化して `results/output.csv` を作る

```powershell
.\.venv\Scripts\python generate_demo.py
```

### 2) `data/base.csv` も新規生成してから `results/output.csv` を作る

```powershell
.\.venv\Scripts\python generate_demo.py --create-base --rows 100 --name-pool-size 15
```

## 主なオプション

- `--create-base`: `data/base.csv` を先に生成
- `--rows`: 生成行数（`--create-base` 時に使用）
- `--name-pool-size`: 氏名候補数。小さいほど重複が増える
- `--seed`: 乱数シード
- `--locale`: Faker ロケール（既定: `ja_JP`）

## 備考

- `data/base.csv` が存在しない状態で `--create-base` なし実行するとエラーになります。
- `results/*` は `.gitignore` 対象です（`results/.gitkeep` を除く）。
- 文字コードは `utf-8-sig` で出力しています。
