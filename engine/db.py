import csv
import sqlite3

conn = sqlite3.connect("tony.db")
cursor = conn.cursor()

query = "CREATE TABLE IF NOT EXISTS sys_command(id integer primary key, name VARCHAR(100), path VARCHAR(1000))"
cursor.execute(query)

# query = "INSERT INTO sys_command VALUES (null,'xampp', 'C:\\xampp\\xampp-control.exe')"
# cursor.execute(query)
# conn.commit()

# query = "INSERT INTO web_command VALUES (null,'w3school', 'https://www.w3schools.com/')"
# cursor.execute(query)
# conn.commit()

#query = "CREATE TABLE IF NOT EXISTS web_command(id integer primary key, name VARCHAR(100), url VARCHAR(1000))"
#cursor.execute(query)
#conn.commit()


# cursor.execute("UPDATE sys_command SET name = 'onenote' WHERE name = 'one note'")
# conn.commit()

# query = "DELETE FROM contacts"
# cursor.execute(query)
# conn.commit()

# cursor.execute("DROP TABLE IF EXISTS contacts")
# conn.commit()


# Create a table with the desired columns
#cursor.execute('''CREATE TABLE IF NOT EXISTS contacts (id integer primary key, name VARCHAR(200), mobile_no VARCHAR(255), email VARCHAR(255) NULL)''')


# Specify the column indices you want to import (0-based index)
# Example: Importing the 1st and 3rd columns
# desired_columns_indices = [0, 30]

# # Read data from CSV and insert into SQLite table for the desired columns
# with open('contacts.csv', 'r', encoding='utf-8') as csvfile:
#     csvreader = csv.reader(csvfile)
#     for row in csvreader:
#         if len(row) < max(desired_columns_indices) + 1:
#             continue  # skip incomplete rows
#         selected_data = [row[i] for i in desired_columns_indices]
#         cursor.execute(''' INSERT INTO contacts (id, name, mobile_no, email) VALUES (null, ?, ?, ?);''', tuple(selected_data))

# conn.commit()
# conn.close() 


desired_columns_indices = [0, 18]  # 0 = First Name, 18 = Phone 1 - Value

with open('contacts.csv', 'r', encoding='utf-8') as csvfile:
    csvreader = csv.reader(csvfile)  # ← FIXED: removed tab delimiter
    next(csvreader)  # Skip header row
    for row in csvreader:
        if len(row) < max(desired_columns_indices) + 1:
            continue  # skip rows with missing data
        selected_data = [row[i].strip() for i in desired_columns_indices]
        if selected_data[0] and selected_data[1]:
            selected_data.append('')  # Add empty email for 3 placeholders
            cursor.execute('''
                INSERT INTO contacts (id, name, mobile_no, email)
                VALUES (null, ?, ?, ?);
            ''', tuple(selected_data))

conn.commit()
conn.close()

# cursor.execute('''
#     INSERT INTO contacts (id, name, mobile_no, email)
#     VALUES (null, ?, ?, ?)
# ''', ('jimit', '7778867308', None))



