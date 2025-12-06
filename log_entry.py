import sqlite3
from datetime import date

# Get today's date in YYYY-MM-DD format
today = str(date.today())

# Ask user for input
print("📊 Health Log for", today)
sleep = float(input("Hours of sleep: "))
steps = int(input("Steps walked: "))
mood = int(input("Mood (1-5, 5 = best): "))

# Validate mood
if mood < 1 or mood > 5:
    print("⚠️ Mood must be between 1 and 5!")
else:
    # Save to database
    conn = sqlite3.connect('health.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO daily_logs (date, sleep_hours, steps, mood)
        VALUES (?, ?, ?, ?)
    ''', (today, sleep, steps, mood))
    
    conn.commit()
    conn.close()
    print("✅ Data saved!")