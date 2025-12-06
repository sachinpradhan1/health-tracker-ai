import sqlite3
from datetime import datetime, timedelta

# Connect to database
conn = sqlite3.connect('health.db')
cursor = conn.cursor()

# Generate 10 days of sample data (starting from 2025-11-27)
start_date = datetime(2025, 11, 27)
sample_entries = [
    (start_date + timedelta(days=i), 6.5 + (i % 3), 5000 + i*800, 3 + (i % 3))
    for i in range(10)
]

# Insert only if not already exists (avoid duplicates)
for entry in sample_entries:
    date_str = entry[0].strftime('%Y-%m-%d')
    cursor.execute('SELECT 1 FROM daily_logs WHERE date = ?', (date_str,))
    if not cursor.fetchone():
        cursor.execute('''
            INSERT INTO daily_logs (date, sleep_hours, steps, mood)
            VALUES (?, ?, ?, ?)
        ''', (date_str, entry[1], entry[2], entry[3]))

conn.commit()
conn.close()
print("✅ Added up to 10 sample entries (without duplicates)!")