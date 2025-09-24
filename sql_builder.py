"""
SQL Builder Utility
-------------------
pandas.DataFrame から SQL 文を一括生成するユーティリティクラス。

機能:
    - INSERT 文生成
    - UPDATE 文生成（主キー必須）
    - SQL ファイル保存
"""

import pandas as pd
import os
from datetime import datetime


class SQLBuilder:
    """
    SQL 文バルク生成ツール。
    """

    @staticmethod
    def build_insert_sql(table_name: str, df: pd.DataFrame) -> list[str]:
        """
        INSERT 文を一括生成する。

        Args:
            table_name (str): 挿入対象テーブル名
            df (pd.DataFrame): 挿入データ

        Returns:
            list[str]: 各行ごとの INSERT 文リスト
        """
        sql_list = []
        for _, row in df.iterrows():
            fields, values = [], []
            for col, val in row.items():
                fields.append(col)
                if pd.isna(val) or str(val).strip() in ["", "None", "nan", "不明"]:
                    values.append("NULL")
                else:
                    # SQL 用に文字列を整形（クォート、改行削除など）
                    v = (
                        str(val)
                        .replace("'", "''")       # シングルクォートをエスケープ
                        .replace('_x000D_', ' ')
                        .replace('_x000A_', ' ')
                        .replace('\n', ' ')
                        .replace('\r', ' ')
                    )
                    values.append(f"'{v}'")
            sql = f"INSERT INTO {table_name} ({', '.join(fields)}) VALUES ({', '.join(values)});"
            sql_list.append(sql)
        return sql_list

    @staticmethod
    def build_update_sql(table_name: str, df: pd.DataFrame, key_field: str) -> list[str]:
        """
        UPDATE 文を一括生成する。

        Args:
            table_name (str): 更新対象テーブル名
            df (pd.DataFrame): 更新データ
            key_field (str): 主キー列名（WHERE 句に使用）

        Returns:
            list[str]: 各行ごとの UPDATE 文リスト
        """
        sql_list = []
        for _, row in df.iterrows():
            set_clauses = []
            where_clause = ""
            for col, val in row.items():
                if col == key_field:
                    # 主キー列は WHERE 句に使用
                    if pd.isna(val) or str(val).strip() in ["", "None", "nan", "不明"]:
                        where_clause = f"{key_field} IS NULL"
                    else:
                        v = str(val).replace("'", "''").replace('\n', ' ').replace('\r', ' ')
                        where_clause = f"{key_field}='{v}'"
                else:
                    # SET 句を生成
                    if pd.isna(val) or str(val).strip() in ["", "None", "nan", "不明"]:
                        set_clauses.append(f"{col}=NULL")
                    else:
                        v = (
                            str(val)
                            .replace("'", "''")
                            .replace('_x000D_', ' ')
                            .replace('_x000A_', ' ')
                            .replace('\n', ' ')
                            .replace('\r', ' ')
                        )
                        set_clauses.append(f"{col}='{v}'")
            sql = f"UPDATE {table_name} SET {', '.join(set_clauses)} WHERE {where_clause};"
            sql_list.append(sql)
        return sql_list

    @staticmethod
    def save_sql_file(sql_list: list[str], table_name: str, mode: str) -> str:
        """
        SQL 文リストをファイルとして保存する。

        Args:
            sql_list (list[str]): SQL 文リスト
            table_name (str): テーブル名（ファイル名に使用）
            mode (str): "insert" または "update"

        Returns:
            str: 保存先ファイルのパス
        """
        timestamp = datetime.now().strftime('%Y%m%d_%H%M')
        file_name = f"{table_name}_{mode}_{timestamp}.sql"
        save_path = os.path.join(os.getcwd(), file_name)

        with open(save_path, 'w', encoding='utf-8') as f:
            for sql in sql_list:
                f.write(sql + '\n')

        return save_path
