import sqlite3

conn = sqlite3.connect("fraud_system.db")

cursor = conn.cursor()

cursor.execute(
    """
    UPDATE users
    SET role='admin'
    WHERE username='admin'
    """
)

conn.commit()

print("Admin Role Updated Successfully")