import os
from getpass import getpass

import mysql.connector 
from mysql.connector import Error



def create_connection():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='agentic_b1',
            user='root',
            password=getpass("Enter your MySQL password: "),
            port=3306,
            use_pure=True
        )
        print("Connection to MySQL database established successfully.")
        cursor = connection.cursor()
        cursor.execute("SELECT * from students")

        students = cursor.fetchall()

        for student in students:
            print(student)
        
        cursor.close()
          
        return connection
    except Error as e:
        print(f"Error while connecting to MySQL: {e}")
        return None

    finally:
        if connection.is_connected():
            connection.close()
            print("MySQL connection is closed.")

connection = create_connection()