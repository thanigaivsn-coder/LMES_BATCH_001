import sqlite3

connection = sqlite3.connect("uptor_001.db")
cursor = connection.cursor()
connection.commit()
connection.close()
