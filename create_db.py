import pandas as pd
import sqlite3
from utils import *

# conn = sqlite3.connect("data.db")
# df = pd.read_excel("Tech_Club_inventory_updated.xlsx")

# df.to_sql("Sheet1",conn, if_exists="replace",index=False)


with sqlite3.connect("data.db") as conn:
    cursor = conn.cursor()
    name = "test item 2"
    cursor.execute("SELECT * FROM Sheet1 WHERE Name = ?",(name,))
    row = cursor.fetchall()
    print(row)