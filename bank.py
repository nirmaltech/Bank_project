import sqlite3
import random
import string


class Bank:
    database = "bank.db"

    # -------------------------
    # Connect database
    # -------------------------
    @classmethod
    def connect(cls):
        return sqlite3.connect(cls.database)

    # -------------------------
    # Create table first time
    # -------------------------
    @classmethod
    def setup(cls):
        conn = cls.connect()
        cur = conn.cursor()

        cur.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            email TEXT,
            pin INTEGER,
            account_no TEXT UNIQUE,
            balance INTEGER DEFAULT 0
        )
        """)

        conn.commit()
        conn.close()

    # -------------------------
    # Generate account number
    # -------------------------
    @classmethod
    def generate_account_number(cls):
        chars = random.choices(string.ascii_letters, k=3) + \
                random.choices(string.digits, k=3) + \
                random.choices("!@#$%^&*", k=1)

        random.shuffle(chars)
        return ''.join(chars)

    # -------------------------
    # Create account
    # -------------------------
    @classmethod
    def create_account(cls, name, age, email, pin):

        if age < 18 or len(str(pin)) != 4:
            return None, "Age 18+ and PIN must be 4 digits"

        acc_no = cls.generate_account_number()

        conn = cls.connect()
        cur = conn.cursor()

        cur.execute("""
        INSERT INTO users(name, age, email, pin, account_no, balance)
        VALUES (?, ?, ?, ?, ?, 0)
        """, (name, age, email, pin, acc_no))

        conn.commit()
        conn.close()

        return {"accountNo.": acc_no}, "Account created successfully"

    # -------------------------
    # Find user
    # -------------------------
    @classmethod
    def find_user(cls, acc_no, pin):
        conn = cls.connect()
        cur = conn.cursor()

        cur.execute("""
        SELECT name, age, email, balance
        FROM users
        WHERE account_no=? AND pin=?
        """, (acc_no, pin))

        row = cur.fetchone()
        conn.close()

        if row:
            return {
                "name": row[0],
                "age": row[1],
                "email": row[2],
                "balance": row[3]
            }
        return None

    # -------------------------
    # Deposit
    # -------------------------
    @classmethod
    def deposit(cls, acc_no, pin, amount):

        conn = cls.connect()
        cur = conn.cursor()

        cur.execute("""
        UPDATE users
        SET balance = balance + ?
        WHERE account_no=? AND pin=?
        """, (amount, acc_no, pin))

        conn.commit()
        success = cur.rowcount > 0
        conn.close()

        return success, "Deposit successful" if success else "Invalid account"

    # -------------------------
    # Withdraw
    # -------------------------
    @classmethod
    def withdraw(cls, acc_no, pin, amount):

        conn = cls.connect()
        cur = conn.cursor()

        cur.execute("""
        SELECT balance FROM users
        WHERE account_no=? AND pin=?
        """, (acc_no, pin))

        row = cur.fetchone()

        if not row:
            conn.close()
            return False, "Invalid account"

        if row[0] < amount:
            conn.close()
            return False, "Insufficient balance"

        cur.execute("""
        UPDATE users
        SET balance = balance - ?
        WHERE account_no=? AND pin=?
        """, (amount, acc_no, pin))

        conn.commit()
        conn.close()

        return True, "Withdraw successful"
