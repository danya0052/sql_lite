import sqlite3

conn = sqlite3.connect("test.bd") #Подключение к базе данных
cur = conn.cursor() #Через курсор отправляются sql команды

cur.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRYMARY KEY, name TEXT, age INTEGER)")
#Создаём таблицу users если она ещё не создана, внутри скобок перечисляем столбцы

cur.execute("INSERT INTO users (name, age) VALUES ('Иван', 30)")
cur.execute("INSERT INTO users (name, age) VALUES ('Анна', 25)")

conn.commit()
conn.close()


conn = sqlite3.connect("test.bd") #Подключение к базе данных
cur = conn.cursor() #Через курсор отправляются sql команды


cur.execute("SELECT * FROM users")
rows = cur.fetchall()

for row in rows:
    print(row)


conn.close()