import json
pokedex = open("./pokedex.json", encoding="utf8")
data = json.load(pokedex)
print(data[0])

import json
moves = open("./moves.json", encoding = "utf8")
data += json.load(moves)
print(moves)