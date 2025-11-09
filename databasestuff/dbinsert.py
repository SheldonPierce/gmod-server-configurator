import sqlite3

connection = sqlite3.connect("server_config.db")
cursor = connection.cursor()

# makes sure the table exists
cursor.execute("CREATE TABLE IF NOT EXISTS config (title TEXT, gamemode TEXT, map TEXT, collection TEXT, players TEXT, password TEXT)")

connection.commit()

print("config title: ")
title = input()
print("gamemode: ")
gamemode = input()
print("map: ")
map = input()
print("collection: ")
collection = input()
print("players: ")
players = input()
print("password: ")
password = input()

cursor.execute("INSERT INTO config (title, gamemode, map, collection, players, password) VALUES (?,?,?,?,?,?)", (title, gamemode, map, collection, players, password))
connection.commit()

for row in cursor.execute("SELECT * FROM config"):
    print(row)

connection.close()