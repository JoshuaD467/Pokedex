import json
pokedex = open("./pokedex.json", encoding="utf8")
data = json.load(pokedex)
moves = open("./moves.json", encoding="utf8")
data2 = json.load(moves)

for pokemon in data:
  print(pokemon['name']['english'])

def pokemon_printer():
  found = False
  while found == False:
    language = input("Choose a language (English,Chinese,Japanese,French): ").lower()
    if language in data[0]['name']:
      found = True
    if found == False:
      print(f"Language not found. Please try again.")

  found_id = False
  while found_id == False:
    try:
      id = int(input("Enter the pokemon id (1 - 809): "))
      if 1 <= id <= 809:
        print (data[id - 1]['name'][language])
        found_id = True
      if found_id == False:
        print("Id not found. Try again.")
    except ValueError:
      print("Invalid Id please try again.")
pokemon_printer()


def pokemon_type():
  found_type = False
  while found_type == False:
    type = input("Enter a pokemon type: ").capitalize()
    for pokemon in data:
      if type in pokemon['type']:
        print(pokemon['name']['english'])
        found_type = True
    if found_type == False:
      print(f"No pokemon found for that type. Please try again.")
pokemon_type()
      
def pokemon_searcher():
  found_name = False
  while found_name == False:
    search = input("Enter a pokemon name: ").lower()
    for pokemon in data:
      if search in pokemon['name']['english'].lower():
        print(pokemon['name']['english'])
        found_name = True
    if found_name == False:
      print("No pokemon found for this name. Please try again.")
pokemon_searcher()

def pokemon_moves():
  found_pokemon = False
  moves = input("Enter a pokemon name to see their moves: ").lower()
  for pokemon in data:
    if pokemon['name']['english'].lower() == moves:
      found_pokemon = True
  if found_pokemon == False:
      print("Please try again.")

  found_move = False
  while found_move == False:
    for move in data2:
      if move['type'] in pokemon ['type']:
        print(f"{move['ename']} ({move['type']}) - Power: {move['power']}, Accuracy: {move['accuracy']}, PP: {move['pp']}")
        found_move = True
    if found_move == False:
      print("No pokemon found for that name. Please try again.")
pokemon_moves()

# Create a function that will take the data from the JSON file and you will iterate through the list of 
# pokemon and print each pokemons name.

# Add a language choice feature and print the pokemons name based on the user input.

# Develop a function that creates a new list of pokemon based on the type the user searched for. 
# If no pokemon was found of that type inform the user.

#Develop a function to find all pokemon matching the name the user searched for. Ex. if "Char" return Charmander, 
#Charmeleon and Charizard. Make the user aware if no pokemon was found. 

#Based on user input, show all moves that a pokemon could learn based on their type. For example, if Charizard is fire/fyling, 
#show all fire and flying moves. HINT import the moves.json file too!
