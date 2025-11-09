import sqlite3

connection = sqlite3.connect("server_config.db")
cursor = connection.cursor()

for row in cursor.execute("SELECT * FROM config"):
    print(row)

print("\nWhat config would you like?")
config = input()

# returns the row with the defined title
cursor.execute("SELECT * FROM config WHERE title=:c", {"c": config})
titlesearch = cursor.fetchone() # returns a tuple instead of a list of tuples
if titlesearch:
    print("gamemode: " + titlesearch[1])
else:
    print("the config does not exist!")