import sqlite3

conn = sqlite3.connect("university.db")
cursor = conn.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS student(
    id INTEGER PRIMARY KEY,
    name TEXT,
    course TEXT,
    marks INTEGER
)""")

conn.commit()

cursor.execute("""INSERT INTO student (name, course, marks)
VALUES (?, ?, ?)""",
("Ali", "CST1510", 79))

cursor.execute("""INSERT INTO student (name, course, marks)
VALUES (?, ?, ?)""",
("Bader", "CST1340", 87))

student = [("Huda", "CST1510", 90),
           ("Sami", "CST1340", 85)]
cursor.executemany("""
INSERT INTO student(name, course, marks)
VALUES (?, ?, ?)""", student)

conn.commit()

cursor.execute("SELECT * FROM student")

records = cursor.fetchall()
for record in records:
    print(record)