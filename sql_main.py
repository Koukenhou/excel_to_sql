"""
Excel → SQL スクリプト自動生成ツール
------------------------------------
本スクリプトは Excel ファイルからデータを読み込み、
INSERT または UPDATE 文を一括生成して .sql ファイルとして保存する。

依存ライブラリ:
    - pandas
    - openpyxl (Excel 読み込み用)

使い方:
    1. Excel ファイルのパス、シート名、テーブル名を設定する。
    2. INSERT または UPDATE のどちらを生成するか選択する。
    3. 実行すると、カレントディレクトリにタイムスタンプ付き .sql ファイルが出力される。

出力例:
    SampleTable_insert_20250924_1425.sql
"""

import pandas as pd
from sql_builder import SQLBuilder

# === 1. Excel 入力パラメータ設定 ===
excel_file_path = r"./example_data.xlsx"  # Excel ファイルのパス（例）
sheet_name = "ConvertedData"              # 対象シート名（例）
table_name = "SampleTable"                # 対象テーブル名（例）
primary_key_column = "ID"                 # 主キー列（UPDATE 用）

# === 2. Excel 読み込み ===
# dtype=str により、すべての列を文字列として扱う
dataframe = pd.read_excel(excel_file_path, sheet_name=sheet_name, dtype=str)

# === 3. SQL 文生成 ===
# INSERT 文生成
insert_sqls = SQLBuilder.build_insert_sql(table_name, dataframe)

# UPDATE 文生成（必要な場合）
# update_sqls = SQLBuilder.build_update_sql(table_name, dataframe, key_field=primary_key_column)

# === 4. SQL ファイル保存 ===
SQLBuilder.save_sql_file(insert_sqls, table_name, "insert")
# SQLBuilder.save_sql_file(update_sqls, table_name, "update")

print("✅ SQL ファイル生成が完了しました。")
