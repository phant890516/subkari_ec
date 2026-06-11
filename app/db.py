# ==========================================================
# Filename      : app/db.py
# Descriptions  : 共用DB接続設定
# ==========================================================
import mysql.connector


def connect_db():
    con = mysql.connector.connect(
        host='localhost',
        user='root',
        passwd='',
        db='db_subkari'
    )
    return con
