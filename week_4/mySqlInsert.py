#inserting data in mysql database
#database connectivity in python

import mysql.connector

conn = None
myCursor = None

try:
    
    conn = mysql.connector.connect(host="127.0.0.1", 
                                   user="root", 
                                   passwd="root",
                                   database="demo")
    myCursor = conn.cursor()
    sql = myCursor.execute("INSERT INTO student (sid, cgpa, course, sname) VALUES (110, 7.24, 'python AI developer', 'Akshay Shinde')")

    # 1. Save the changes permanently to the database
    conn.commit()
    print(myCursor.rowcount, "record inserted.")

    # 2. Fetch and print the rows if you want to verify the insert
    myCursor.execute("SELECT * FROM student")
    for row in myCursor.fetchall():
        print(row)

except Exception as e:
    print("ERROR : ",e)

finally:
    # 3. Close cursor and connection safely
    if myCursor:
        myCursor.close()
    if conn and conn.is_connected():
        conn.close()