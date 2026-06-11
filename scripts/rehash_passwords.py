# ==========================================================
# Filename      : scripts/rehash_passwords.py
# Descriptions  : m_account.password を werkzeug ハッシュへ移行する
# Usage         : python scripts/rehash_passwords.py
# ==========================================================
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from werkzeug.security import generate_password_hash, check_password_hash
from app.db import connect_db


def is_hashed(password):
    return password.startswith(('pbkdf2:', 'scrypt:', 'argon2:'))


def main():
    con = connect_db()
    cur = con.cursor(dictionary=True)

    cur.execute("SELECT id, password FROM m_account")
    accounts = cur.fetchall()

    updated = 0
    for account in accounts:
        password = account['password']
        if is_hashed(password):
            continue

        cur.execute(
            "UPDATE m_account SET password = %s WHERE id = %s",
            (generate_password_hash(password), account['id'])
        )
        updated += 1

    con.commit()
    cur.close()
    con.close()

    print(f"{len(accounts)} 件中 {updated} 件のパスワードをハッシュ化しました。")


if __name__ == '__main__':
    main()
