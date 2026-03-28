import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="phonebook_db",
    user="postgres",
    password="your_password"
)
cur = conn.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS phonebook (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50),
    phone VARCHAR(20)
)
""")
conn.commit()
cond = True
while cond:
    print()
    print("1-add")
    print("2-view")
    print("3-find")
    print("4-remove")
    print("5-exit")

    choice = input("choose: ")
    if choice == "1":
        name = input("Name: ")
        phone = input("Phone number: ")
        cur.execute("INSERT INTO phonebook (name, phone) VALUES (%s, %s)", (name, phone))
        conn.commit()
        print("Contact successfuly added")
    elif choice == "2":
        cur.execute("SELECT * FROM phonebook")
        rows = cur.fetchall()
        for row in rows:
            print(row)
    elif choice == "3":
        name = input("Your name: ")
        cur.execute("SELECT * FROM phonebook WHERE name = %s", (name,))
        rows = cur.fetchall()
        for row in rows:
            print(row)
    elif choice == "4":
        id = input("Your id: ")
        cur.execute("DELETE FROM phonebook WHERE id = %s", (id,))
        conn.commit()
        print("Contact has been removed")
    elif choice == "5":
        cond = False
cur.close()
conn.close()

