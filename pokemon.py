import requests

def get_pokemon(name):
    url = "https://pokeapi.co/api/v2/pokemon/" + name.lower()
    response = requests.get(url)
    
    if response.status_code == 404:
        print("Pokemon not found. Try again.")
        return None
    
    data = response.json()
    
    # Get the states of the pokemon
    total = 0
    for s in data["stats"]:
        total += s["base_stat"]
    
    speed = 0
    for s in data["stats"]:
        if s["stat"]["name"] == "speed":
            speed = s["base_stat"]
    
    types = []
    for t in data["types"]:
        types.append(t["type"]["name"])
    
    pokemon = {
        "name": data["name"],
        "types": types,
        "total": total,
        "speed": speed
    }
    
    return pokemon


#Build team
team = []
print("Enter up to 6 Pokemon names (type 'done' to stop)")

while len(team) < 6:
    name = input("Enter Pokemon name or ID: ")
    
    if name.lower() == "done":
        break
    
    pokemon = get_pokemon(name)
    
    if pokemon is not None:
        team.append(pokemon)
        print("Added", pokemon["name"])


# print summary table
print("\n--- Team Summary ---")
print(f"{'Name':<15} {'Types':<20} {'Total Stats':<12} {'Speed'}")
print("-" * 55)
for p in team:
    types_str = "/".join(p["types"])
    print(f"{p['name']:<15} {types_str:<20} {p['total']:<12} {p['speed']}")


# find strongest and fastest
strongest = team[0]
fastest = team[0]

for p in team:
    if p["total"] > strongest["total"]:
        strongest = p
    if p["speed"] > fastest["speed"]:
        fastest = p

print("\nStrongest Pokemon:", strongest["name"], "with", strongest["total"], "total base stats")
print("Fastest Pokemon:", fastest["name"], "with", fastest["speed"], "speed")


# check for type overlap
print("\nChecking for type overlap...")
type_list = []
for p in team:
    for t in p["types"]:
        type_list.append(t)

for t in type_list:
    if type_list.count(t) >= 2:
        print("Warning: More than one Pokemon has the", t, "type")


# part 3 - average stats
total_sum = 0
for p in team:
    total_sum += p["total"]
average = total_sum / len(team)
print("\nAverage total base stats:", round(average, 1))


# part 3 - capture rates
print("\nCapture Rates:")
for p in team:
    url = "https://pokeapi.co/api/v2/pokemon-species/" + p["name"]
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        print(p["name"], "-", data["capture_rate"], "/ 255")


# part 3 - save to file
file = open("team_summary.txt", "w")
file.write("My Pokemon Team\n")
file.write("-" * 40 + "\n")
for p in team:
    types_str = "/".join(p["types"])
    file.write(p["name"] + " | " + types_str + " | Total: " + str(p["total"]) + "\n")
file.write("\nStrongest: " + strongest["name"] + "\n")
file.write("Fastest: " + fastest["name"] + "\n")
file.close()
print("\nTeam saved to team_summary.txt")