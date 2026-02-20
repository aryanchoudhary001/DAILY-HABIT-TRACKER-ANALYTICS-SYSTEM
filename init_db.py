import sqlite3

# Connect to SQLite database (will create database.db if it doesn't exist)
conn = sqlite3.connect('database.db')
cursor = conn.cursor()

# Create habits table
cursor.execute("""
CREATE TABLE IF NOT EXISTS habits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    habit_name TEXT NOT NULL,
    description TEXT,
    date TEXT NOT NULL,
    status TEXT DEFAULT 'Pending'
)
""")

# Optional: insert sample data
cursor.execute("""
INSERT INTO habits (habit_name, description, date, status)
VALUES 
('Morning Exercise', '30 mins jogging', '2026-02-15', 'Pending'),
('Read Book', 'Read 20 pages', '2026-02-15', 'Pending'),
('Meditation', '10 mins meditation', '2026-02-15', 'Completed')
""")

conn.commit()
conn.close()

print("Database created successfully with 'habits' table!")