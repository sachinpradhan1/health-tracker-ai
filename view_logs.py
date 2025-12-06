import sqlite3

conn = sqlite3.connect('health.db')
cursor = conn.cursor()

# Fetch all rows
cursor.execute('SELECT date, sleep_hours, steps, mood FROM daily_logs ORDER BY date')
rows = cursor.fetchall()

if rows:
    print("\n📅 Your Health Log:")
    print("Date        | Sleep | Steps | Mood")
    print("-" * 35)
    for row in rows:
        print(f"{row[0]} | {row[1]:>5} | {row[2]:>5} | {row[3]:>4}")
else:
    print("📭 No logs yet. Run log_entry.py first!")

conn.close()