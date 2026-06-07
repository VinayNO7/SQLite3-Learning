import sqlite3

with sqlite3.connect("demo.db") as conn:

    print("Database created successfully")

    cur = conn.cursor()

    cur.execute("""
            CREATE TABLE IF NOT EXISTS students(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                   name TEXT NOT NULL,
                   age INTEGER,
                   grade TEXT
                   )
            """)

    cur.execute("insert into students(name, age, grade) values(?,?,?)", ("rock", 20, "A"))

    cur.execute("UPDATE students SET grade = ? WHERE name = ?", ("A+", "vinay"))

    cur.execute('DELETE FROM students WHERE name = ?', ("hello",))

    cur.execute('SELECT * FROM students')
    data = cur.fetchall()

    for i in data:
        print(i)

    cur.execute("PRAGMA table_info(students)")
    info = cur.fetchall()
    for i in info:
        print(i)

    cur.execute('DROP TABLE IF EXISTS students')

conn.close()
