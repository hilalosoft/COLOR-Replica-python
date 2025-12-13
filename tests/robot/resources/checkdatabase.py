import sqlite3

conn = sqlite3.connect('BGLocators.db')

cursor = conn.cursor()

cursor.execute('SELECT * FROM locator')

rows = cursor.fetchall()

for row in rows:
    print(row)

cursor.close()
conn.close()
