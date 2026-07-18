import sqlite3
conn= sqlite3.connect("contact.db")
cur= conn.cursor()
cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        phone_number TEXT
        
        )""")
conn.commit()
def add_contact():
    name= input("Enter the name")
    phone=input("Enter phone number")
    cur.execute("INSERT INTO users (name,phone_number) values(?,?)",(name,phone))
    conn.commit()
    print("the number has been added",name,"\n",phone)
def search():
    name=input('Enter name to search')
    cur.execute("SELECT * FROM users WHERE name LIKE ?",("%"+name+"%",))
    result= cur.fetchall()
    if result:
        for row in result:
            print(f"id: {row[0]}")
            print(f"name:{row[1]}")
            print(f"phone number: {row[2]}")
    else:
        print("no contact")
def veiw():
    cur.execute("SELECT * FROM users ")
    contacts=cur.fetchall()
    if contacts:
        for row in contacts:
            print(f"id: {row[0]}")
            print(f"name:{row[1]}")
            print(f"phone number: {row[2]}")
    else:
        print("no save")
def main():
    while True:
        print("_____________________________",end='\n')
        print("1. add contact")
        print("2.search contact")
        print("3.veiw all contact")
        print("4.quit")
        user_input=int(input("Enter: "))
        if user_input not in [1,2,3,4]:
            print("not a valid choic")
            continue
        if user_input == 1:
            add_contact()
        elif user_input == 2:
            search()
        elif user_input == 3:
            veiw()
        elif user_input == 4:
            
            conn.close()
            break



            
        print("_____________________________",end='\n')
if __name__ == '__main__':
    main()



