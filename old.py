# TODO could even slap it into a tkinter gui make it look snazzy and easier to use, might be good for opensource github

from subprocess import Popen    # could implement auto launch functionallity
import tkinter as tk
import os


def write_to_bat(players, gamemode, map, collection, password):
    file_contents = f'start "SRCDS" /B srcds.exe -game garrysmod -port 27015 -conclearlog -console -condebug -tvdisable -maxplayers {players} +gamemode {gamemode} +r_hunkalloclightmaps 0 +map {map} -tickrate 66 +fps_max 66 +host_workshop_collection "{collection}" +sv_lan 0 +sv_password "{password}"'
    bat_file = open(server_dir + "\\server.bat", "w") # opens the bat file with write permission
    bat_file.write(file_contents)
    bat_file.close()


file = open("info.txt", "r")    # opens the info.txt file to get the server path
server_dir = file.read().replace("\\", "\\\\")  # replaces any slash with two slashes
file.close()

player_cnt = "32"
sv_password = ""
gamemodes_list = os.listdir(server_dir + "\\garrysmod\\gamemodes")  # gathers all downloaded gamemodes into a list!
maps = os.listdir(server_dir + "\\garrysmod\\maps")
workshop_collections = {"murder": "3047537309", "terrortown": "3048037180", "sandbox": "3047918185", "prop_hunt": "3427025397"}


new_maps = []
for map in maps:
    if map.endswith(".bsp"):    # if the map does end with .bsp add it to the new list and replace the ".bsp" with empty string
        new_maps.append(map.replace(".bsp", ""))
maps = new_maps
del new_maps    # not needed

    # i can use the chosen gamemode to dynamically choose the correct workshop collection

while True:
    print("How many players would you like?\n")
    player_cnt = input()
    try:
        if int(player_cnt) > 32:
            print("oops too many players!\n")
        elif int(player_cnt) < 2:
            print("cannot be less than 2!\n")
        else:
            break
    except ValueError:
        print("must be a number!\n")

print("server password?\n")
sv_password = input()

print("what gamemode would you like?\n")
for mode in gamemodes_list:
    print(mode)
print("\n")

while True:
    chosen_mode = input()
    if chosen_mode not in gamemodes_list:
        print("mode does not exist!")
    else:
        break
chosen_collection = workshop_collections.get(chosen_mode)
if(chosen_collection is None):
    chosen_collection = workshop_collections.get("sandbox")
    print("no collection for chosen gamemode, defaulting to sandbox collection\n")

print("what map would you like?\n")
for map in maps:
    print(map)
print("\n")

while True:
    chosen_map = input()
    if chosen_map not in maps:
        print("map does not exist!")
    else:
        break

write_to_bat(player_cnt, chosen_mode, chosen_map, chosen_collection, sv_password)
print("server bat created, password is: " + sv_password)