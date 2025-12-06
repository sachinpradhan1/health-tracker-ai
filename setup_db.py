import sqlite3

# Connect to SQLite database (creates file if it doesn't exist)
conn = sqlite3.connect('health.db')

# Create a cursor to run SQL commands
cursor = conn.cursor()

# Create table for daily logs
cursor.execute('''
    CREATE TABLE IF NOT EXISTS daily_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT NOT NULL,
        sleep_hours REAL NOT NULL,
        steps INTEGER NOT NULL,
        mood INTEGER NOT NULL  -- 1 (bad) to 5 (great)
    )
''')

# Save changes and close
conn.commit()
conn.close()

print("✅ Database 'health.db' and table 'daily_logs' created!")