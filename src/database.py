import sqlite3

# ---------------------------------------------------
# DATABASE CONNECTION
# ---------------------------------------------------

conn = sqlite3.connect(
    "fraud_system.db",
    check_same_thread=False
)

cursor = conn.cursor()

# ---------------------------------------------------
# USERS TABLE
# ---------------------------------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT UNIQUE,

    password TEXT,

    role TEXT DEFAULT 'user',

    status TEXT DEFAULT 'active'
)
""")

# ---------------------------------------------------
# PREDICTIONS TABLE
# ---------------------------------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS predictions (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT,

    prediction TEXT,

    probability REAL,

    amount REAL,

    transaction_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# ---------------------------------------------------
# FRAUD ALERTS TABLE
# ---------------------------------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS fraud_alerts (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT,

    probability REAL,

    alert_message TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# ---------------------------------------------------
# FRAUD CASES TABLE
# ---------------------------------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS fraud_cases (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT,

    probability REAL,

    amount REAL,

    priority TEXT DEFAULT 'Medium',

    status TEXT DEFAULT 'Pending',

    assigned_to TEXT DEFAULT 'Unassigned',

    notes TEXT DEFAULT '',

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# ---------------------------------------------------
# NOTIFICATIONS TABLE
# ---------------------------------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS notifications (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT,

    message TEXT,

    type TEXT,

    is_read INTEGER DEFAULT 0,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()