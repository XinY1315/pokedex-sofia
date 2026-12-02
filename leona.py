import json
pokedex = open("./pokedex.json", encoding="utf8")
data = json.load(pokedex)
print(pokedex)

import json
moves = open("./moves.json", encoding = "utf8")
abilities = json.load(moves)
print(moves)

import json
types = open("./types.json", encoding = "utf8")
attributes = json.load(types)
print(types)

def languages(language):
    language = input("what language do you want")
    if language == True(len.data):
        print(data["name"])
    else:
        language == False(len.data)
        print("not exactly")