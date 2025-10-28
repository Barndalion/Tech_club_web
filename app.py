
from flask import Flask, render_template,request,url_for,redirect,make_response
from utils import *
import sqlite3
import os

PATH = "C:/Users/darel/OneDrive/Desktop/Tech_club_web/static"
app = Flask(__name__)

path = '/Users/darel/OneDrive/Desktop/Tech_club_web/static'
@app.route("/", methods=['POST','GET'])
def index():
    if request.method == 'POST':
        query = request.form["item"]
        q= query.lower()
        info = partial_search(path,q)
        if not info:
            return render_template("test.html", msg = f"No Item called {query} Found!")
        return render_template("test.html", info = info,message=f"You Search For: {query}")
    return render_template("test.html")

@app.route("/inventory", methods=['POST','GET'])
def inventory():
    info = all_equip(path)
    return render_template("inventory.html",info=info)

@app.route("/add", methods=['POST','GET'])
def add():
    if request.method == 'POST':
        if 'myFile' not in request.files:
            return render_template("add.html", msg="No file part in request")

        file = request.files['myFile']
        item_name = request.form['item_name']
        stock = request.form['stock']
        comment = request.form['comment']
        location = request.form['location']
        if file.filename != '':
            # Create normalized name without extension first
            normalized_name = item_name.replace(" ", "_")
            new_name = f"{normalized_name}.jpg"
            print(location, new_name, stock, comment)
            filepath = os.path.join(PATH, new_name)
            file.save(filepath)

            with sqlite3.connect("data.db") as conn:
                cursor = conn.cursor()
                # Store the normalized_name (without .jpg) in the database
                cursor.execute("INSERT INTO Sheet1 (Location,Name,Amount,Comment) VALUES (?,?,?,?)",
                             (location, normalized_name, stock, comment))
                conn.commit()
 
            return render_template("add.html", msg="File uploaded successfully")

        return render_template("add.html", msg="No file selected")
    return render_template("add.html")

@app.route("/remove", methods=['POST','GET'])
def remove():
    if request.method == 'POST':
        name = request.form['name']
        # Normalize the name same way as in add route
        normalized_name = name.replace(' ', '_')
        filename = f"{normalized_name}.jpg"
        img = os.path.join(PATH, filename)
        print(f"Removing image: {img}")
        try:
            os.remove(img)
            file_msg = "Image removed."
        except FileNotFoundError:
            file_msg = f"No image file found for '{name}' ({img})."

        with sqlite3.connect("data.db") as conn:
            cursor = conn.cursor()
            # Use normalized_name (without .jpg) to match how it was stored
            cursor.execute("DELETE FROM Sheet1 WHERE Name = ?", (normalized_name,))
            conn.commit()

        return render_template("remove.html", msg=file_msg)
    return render_template("remove.html")

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)