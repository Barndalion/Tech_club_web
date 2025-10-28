import os
import sqlite3

def partial_search(path,file_name):
    file_name = file_name.replace(" ","_")
    equipment = []
    with sqlite3.connect("data.db") as conn:
        cursor = conn.cursor()
    for dir,subdir,file in os.walk(path):
        for name in file:
            if file_name in name:
                cursor.execute(f"SELECT * FROM Sheet1 WHERE Name = ?",(name.replace(".jpg",""),))
                row = cursor.fetchone()
                location = find_file(path,name)
                equipment.append([location,row])
    return equipment

def find_file(path,file_name):
    for dirpath, subdir, filname in os.walk(path):
        for names in filname:
            if file_name == names:
                return ("static/"+file_name)


def all_equip(path):
    equipment = []
    with sqlite3.connect("data.db") as conn:
        cursor = conn.cursor()
    for dir,subdir,file in os.walk(path):
        for name in file:
            cursor.execute(f"SELECT * FROM Sheet1 WHERE name = ?",(name.replace(".jpg",""),))
            row = cursor.fetchone()
            location = find_file(path,name)
            equipment.append([location,row])
    return equipment
# path = '/Users/darel/OneDrive/Desktop/Tech_club_web/static'
# print(all_equip(path))

