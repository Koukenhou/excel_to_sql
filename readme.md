# Excel → SQL Script Generator

## 📌 プロジェクト概要 / Project Overview
本ツールは **Excel ファイルのデータを一括で SQL 文（INSERT / UPDATE）に変換** し、  
タイムスタンプ付き `.sql` ファイルとして出力するスクリプトです。  

This tool **converts Excel data into bulk SQL statements (INSERT / UPDATE)**  
and exports them into `.sql` files with timestamps.  
It is especially useful for **municipal infrastructure management** or  
**master data updates in business systems**.

---

## ✅ このスクリプトのメリット / Benefits

- **自動化 / Automation**  
  Excel のデータを手作業で SQL に書き直す必要がなく、効率的。  
  No need to manually rewrite Excel data into SQL; everything is automated.

- **健壮性 / Robustness**  
  空値・特殊文字・改行などを自動処理し、SQL 実行時のエラーを回避。  
  Handles nulls, special characters, and line breaks safely to avoid SQL errors.

- **汎用性 / Versatility**  
  Excel の列名とテーブル列が一致すれば、どのデータにも利用可能。  
  Works with any dataset as long as column names match the database schema.

- **バルク処理 / Bulk Processing**  
  Excel の 1 行 = SQL の 1 文。大量データも効率的に変換可能。  
  Each row in Excel becomes one SQL statement; efficient for bulk data processing.

- **可追跡性 / Traceability**  
  出力ファイルにタイムスタンプが付与され、更新履歴を管理しやすい。  
  Output files include timestamps, making it easy to track update history.

- **拡張性 / Extensibility**  
  INSERT / UPDATE の両方に対応し、将来的に他の SQL 操作にも拡張可能。  
  Supports both INSERT and UPDATE; easily extensible to other SQL operations.

---

## 🛠️ インストール方法 / Installation
```bash
# 必要なライブラリをインストール
pip install pandas openpyxl
