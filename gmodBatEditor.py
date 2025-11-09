# TODO could even slap it into a tkinter gui make it look snazzy and easier to use, might be good for opensource github

from subprocess import Popen    # could implement auto launch functionallity
import tkinter as tk
import os
import json
import sqlite3

connection = sqlite3.connect("server_config.db")
cursor = connection.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS config (gamemode TEXT, map TEXT, collection TEXT, players TEXT, password TEXT)")

connection.commit()
connection.close()

# variables
with open("info.txt", "r") as file:    # opens the info.txt file to get the server path
    server_dir = file.read().replace("\\", "\\\\")  # replaces any slash with two slashes

player_cnt = "32"
sv_password = ""
gamemodes_list = os.listdir(server_dir + "\\garrysmod\\gamemodes")  # gathers all downloaded gamemodes into a list!
maps = os.listdir(server_dir + "\\garrysmod\\maps")
workshop_collections = {}   # dict


def write_to_bat(players, gamemode, map, collection, password):
    file_contents = f'start "SRCDS" /B srcds.exe -game garrysmod -port 27015 -conclearlog -console -condebug -tvdisable -maxplayers {players} +gamemode {gamemode} +r_hunkalloclightmaps 0 +map {map} -tickrate 66 +fps_max 66 +host_workshop_collection "{collection}" +sv_lan 0 +sv_password "{password}"'

    bat_path = os.path.join(server_dir, "server.bat")

    with open(bat_path, "w") as file:
        file.write(file_contents)

    Popen(bat_path, shell=True) # runs the server.bat file

def center_window(root, width=300, height=300):
    # Get screen width and height
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    # Calculate position x, y
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)

    # Set window position
    root.geometry(f"{width}x{height}+{x}+{y}")

def saveButton():
    sv_password = password_entry.get()
    player_cnt = players_entry.get()
    write_to_bat(player_cnt, gamemode_str.get(), map_str.get(), workshop_collections[workshop_collection_str.get()], sv_password)

#   CLEANS UP MAP LIST
new_maps = []
for map in maps:
    if map.endswith(".bsp"):    # if the map does end with .bsp add it to the new list and replace the ".bsp" with empty string
        new_maps.append(map.replace(".bsp", ""))
maps = new_maps
del new_maps    # not needed anymore

#   READ COLLECTIONS FROM JSON
with open("collections.json", "r") as f:
    workshop_collections = json.load(f)

    
# Time for GUI stuff

# window
root = tk.Tk()
root.title("GMOD SERVER")
root.configure(background="grey")
root.resizable(width=False, height= False)
center_window(root, 300, 300)

# option menu strings
gamemode_str = tk.StringVar(root)
gamemode_str.set("sandbox")

map_str = tk.StringVar(root)
map_str.set("gm_flatgrass")

workshop_collection_str = tk.StringVar(root)
workshop_collection_str.set("sandbox")

# widgets
gamemode_txt = tk.Label(root, font=("Courier", 12, "bold"), text="Gamemode:")
maps_txt = tk.Label(root, font=("Courier", 12, "bold"), text="Map:")
workshop_collections_txt = tk.Label(root, font=("Courier", 12, "bold"), text="Collection:")
players_txt = tk.Label(root, font=("Courier", 12, "bold"), text="Players:")
password_txt = tk.Label(root, font=("Courier", 12, "bold"), text="Password:")

players_entry = tk.Entry(root)
players_entry.insert(0, "32")
password_entry = tk.Entry(root)
password_entry.insert(0, "1234")

gamemode_drop = tk.OptionMenu(root, gamemode_str, *gamemodes_list)
gamemode_drop.config(width="20")
maps_drop = tk.OptionMenu(root, map_str ,*maps)
maps_drop.config(width="20")
workshop_collections_drop = tk.OptionMenu(root, workshop_collection_str ,*list(workshop_collections.keys()))
workshop_collections_drop.config(width="20")

save_button = tk.Button(root ,text="Launch", command=lambda:saveButton())

# define grid 2col x 6row
root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=1)
root.rowconfigure(0, weight=1)
root.rowconfigure(1, weight=1)
root.rowconfigure(2, weight=1)
root.rowconfigure(3, weight=1)
root.rowconfigure(4, weight=1)
root.rowconfigure(5, weight=2)

# place a widget
gamemode_txt.grid(row=0,column=0, sticky="EW",padx="10")
gamemode_drop.grid(row=0,column=1, sticky="EW",padx="10")

maps_txt.grid(row=1,column=0,sticky="WE", padx="10")
maps_drop.grid(row=1, column=1,sticky="WE",padx="10")

workshop_collections_txt.grid(row=2, column=0,sticky="WE" ,padx="10")
workshop_collections_drop.grid(row=2,column=1,sticky="WE",padx="10")

players_txt.grid(row=3, column=0, sticky="WE" ,padx="10")
players_entry.grid(row=3, column=1, sticky="WE",padx="10")

password_txt.grid(row=4, column=0, sticky="WE" ,padx="10")
password_entry.grid(row=4, column=1, sticky="WE",padx="10")

save_button.grid(row=5, column=1, sticky='W', pady="5")

root.mainloop()
