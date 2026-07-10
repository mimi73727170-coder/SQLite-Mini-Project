import sqlite3
db = sqlite3.connect("school.db")
cursor = db.cursor()
while True :
    print("\n ===== Teacher Database =====")
    print("1.Show Teacher")
    print("2.Add Teacher")
    print("3.Find Teacher")
    print("4.Update Experience")
    print("5.Delete Teacher")
    print("6.Exit")
    choice = input("Enter choice :")
  
    if choice == "1" :
        cursor.execute("SELECT * FROM teachers")
        teachers = cursor.fetchall()
    
        for teacher in teachers :
            print(teacher)

    elif choice == "2" :
        name = input("Name :")
        subject = input("Subject :")
        experience = int(input("Experience :"))
        cursor.execute(
            "INSERT INTO teachers VALUES(?,?,?)",
            (name,subject,experience)
        )
        db.commit()
        print("Teacher Added!")
    elif choice == "3" :
        name = input("Enter teacher name :")
        cursor.execute(
            "SELECT * FROM teachers WHERE name=?",
            (name,)
        )
        teacher = cursor.fetchone()
        print(teacher)

    elif choice == "4" :
        name = input("Teachers name :")
        experience = int(input("New experience :"))
        cursor.execute(
            "UPDATE teachers SET experience=? WHERE name=?",
            (experience,name)
        )
        db.commit()
        print("Update !")

    elif choice == "5" :
        name = input("Teacher name :")
        cursor.execute(
            "DELETE FROM teachers WHERE name=?",
            (name,)
        )
        db.commit()
        print("Deleted !")

    elif choice == "6" :
        break

    else :
        print("Invalid choice")

db.close()