import json
import random
import uuid

categories = [
    {"id": 1, "name": "Space Odyssey", "slug": "space-odyssey", "description": "Explore the vastness of the universe, epic galactic battles, and the mysteries of uncharted planets."},
    {"id": 2, "name": "Zombie Apocalypse", "slug": "zombie-apocalypse", "description": "Survive in a desolate world overrun by the undead. Trust no one, fight for your life."},
    {"id": 3, "name": "Time Travel", "slug": "time-travel", "description": "Journey through the ages. Alter the past, discover the future, and face the paradoxes of time."},
    {"id": 4, "name": "Crime Empire", "slug": "crime-empire", "description": "Delve into the dark underworld of mafias, heists, and masterminds pulling the strings."},
    {"id": 5, "name": "Monster Universe", "slug": "monster-universe", "description": "Witness the clash of titans. Giant creatures waking up to reclaim the earth from humanity."},
    {"id": 6, "name": "Alien Invasion", "slug": "alien-invasion", "description": "They came from the stars. Earth is under attack by technologically superior extraterrestrial forces."},
    {"id": 7, "name": "Ancient Kingdoms", "slug": "ancient-kingdoms", "description": "Epic tales of forgotten empires, mythical kings, ancient magic, and legendary wars."},
    {"id": 8, "name": "Cyber World", "slug": "cyber-world", "description": "Dive into the digital frontier. Hackers, rogue AI, and virtual realities blurring the line of existence."},
    {"id": 9, "name": "Survival", "slug": "survival", "description": "Man against nature. Extreme conditions, isolated environments, and the raw will to live."},
    {"id": 10, "name": "Super Powers", "slug": "super-powers", "description": "Ordinary people discovering extraordinary abilities. Heroes and villains shaping the fate of the world."},
    {"id": 11, "name": "Underwater Mystery", "slug": "underwater-mystery", "description": "Plunge into the abyss. Uncover secrets hidden in the deepest, darkest trenches of the ocean."},
    {"id": 12, "name": "Detective Stories", "slug": "detective-stories", "description": "Brilliant minds solving the most complex and twisted mysteries. Every clue matters."}
]

images = {
    "Space Odyssey": ["https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=800", "https://images.unsplash.com/photo-1446776811953-b23d57bd21aa?w=800", "https://images.unsplash.com/photo-1462331940025-496dfbfc7564?w=800"],
    "Zombie Apocalypse": ["https://images.unsplash.com/photo-1509248961158-e54f6934749c?w=800", "https://images.unsplash.com/photo-1605806616949-1e87b487cb2a?w=800", "https://images.unsplash.com/photo-1629853903173-774431f31fba?w=800"],
    "Time Travel": ["https://images.unsplash.com/photo-1501139083538-0139583c060f?w=800", "https://images.unsplash.com/photo-1495360010541-f48722b34f7d?w=800", "https://images.unsplash.com/photo-1508614589041-895b88991e3e?w=800"],
    "Crime Empire": ["https://images.unsplash.com/photo-1509907573983-05fbdb4782bb?w=800", "https://images.unsplash.com/photo-1605806616949-1e87b487cb2a?w=800", "https://images.unsplash.com/photo-1555819206-7b30da4f1506?w=800"],
    "Monster Universe": ["https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=800", "https://images.unsplash.com/photo-1534447677768-be436bb09401?w=800", "https://images.unsplash.com/photo-1604085572504-a392ddf0d86a?w=800"],
    "Alien Invasion": ["https://images.unsplash.com/photo-1614728263952-84ea256f9679?w=800", "https://images.unsplash.com/photo-1614730321146-b6fa6a46bcb4?w=800", "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=800"],
    "Ancient Kingdoms": ["https://images.unsplash.com/photo-1533154683836-84ea7a0bc310?w=800", "https://images.unsplash.com/photo-1518991278850-848e3e4a3b7c?w=800", "https://images.unsplash.com/photo-1549887552-cb1071d3e5ca?w=800"],
    "Cyber World": ["https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=800", "https://images.unsplash.com/photo-1515630278258-407f66498911?w=800", "https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=800"],
    "Survival": ["https://images.unsplash.com/photo-1454496522488-7a8e488e8606?w=800", "https://images.unsplash.com/photo-1516934825983-49a62243d4eb?w=800", "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=800"],
    "Super Powers": ["https://images.unsplash.com/photo-1531259683007-016a7b628fc3?w=800", "https://images.unsplash.com/photo-1535666669445-e8c15cd2e7d9?w=800", "https://images.unsplash.com/photo-1608889175123-8ee362201f81?w=800"],
    "Underwater Mystery": ["https://images.unsplash.com/photo-1582967788606-a171c1080cb0?w=800", "https://images.unsplash.com/photo-1544551763-46a013bb70d5?w=800", "https://images.unsplash.com/photo-1682687220742-aba13b6e50ba?w=800"],
    "Detective Stories": ["https://images.unsplash.com/photo-1587391994645-5605d5a7d7b4?w=800", "https://images.unsplash.com/photo-1601362629618-9c1c5a92a95c?w=800", "https://images.unsplash.com/photo-1617180126297-6a56c07ad76e?w=800"]
}

directors = ["Christopher Nolan", "Steven Spielberg", "Denis Villeneuve", "Ridley Scott", "James Cameron", "Peter Jackson", "David Fincher", "Quentin Tarantino", "Guillermo del Toro", "Zack Snyder", "Bong Joon Ho", "Taika Waititi"]
actors_list = ["Leonardo DiCaprio", "Matthew McConaughey", "Anne Hathaway", "Tom Hardy", "Charlize Theron", "Brad Pitt", "Margot Robbie", "Keanu Reeves", "Scarlett Johansson", "Chris Hemsworth", "Idris Elba", "Cillian Murphy", "Emily Blunt", "Ryan Gosling", "Emma Stone", "Christian Bale", "Hugh Jackman", "Zendaya", "Tom Holland", "Florence Pugh"]
countries = ["USA", "UK", "Canada", "Australia", "New Zealand", "South Korea", "Japan", "France", "Germany"]
genres = ["Action", "Sci-Fi", "Drama", "Thriller", "Adventure", "Fantasy", "Mystery", "Horror", "Crime"]

title_components = {
    "Space Odyssey": [("Star", "Beyond", "Galactic", "Void", "Nebula"), ("Trek", "Horizon", "Empire", "Echoes", "Frontier")],
    "Zombie Apocalypse": [("Dead", "Infected", "Last", "Silent", "Blood"), ("City", "Dawn", "Survivors", "Zone", "Bites")],
    "Time Travel": [("Chrono", "Quantum", "Past", "Future", "Paradox"), ("Loop", "Shift", "Machine", "Echo", "Rift")],
    "Crime Empire": [("Dark", "Underworld", "Ruthless", "Shadow", "Blood"), ("Syndicate", "Cartel", "Heist", "Kingpin", "Streets")],
    "Monster Universe": [("Colossal", "Titan", "Beast", "Primal", "Kaiju"), ("Awakening", "Roar", "Island", "Depth", "Clash")],
    "Alien Invasion": [("Extraterrestrial", "Sky", "Orbital", "Silent", "Unknown"), ("Threat", "Arrival", "Strike", "Contact", "Swarm")],
    "Ancient Kingdoms": [("Lost", "Forgotten", "Golden", "Imperial", "Mythic"), ("Throne", "Realm", "Crown", "Dynasty", "Empire")],
    "Cyber World": [("Neon", "Virtual", "Neural", "Digital", "Synth"), ("Grid", "Matrix", "Code", "Link", "Hacker")],
    "Survival": [("Wild", "Frozen", "Desolate", "Lone", "Extreme"), ("Instinct", "Peak", "Abyss", "Wilderness", "Escape")],
    "Super Powers": [("Awakened", "Mutant", "Heroic", "Incredible", "Hidden"), ("Force", "League", "Potential", "Genesis", "Justice")],
    "Underwater Mystery": [("Deep", "Abyssal", "Sunken", "Marine", "Oceanic"), ("Trench", "Secret", "City", "Shadows", "Current")],
    "Detective Stories": [("Midnight", "Twisted", "Hidden", "Fatal", "Silent"), ("Clue", "Murder", "Investigator", "Truth", "Web")]
}

desc_templates = [
    "When a {event} occurs, a group of {people} must {action}. But they soon realize that {twist}. Will they survive the incoming threat?",
    "In a world where {world_state}, one person discovers a secret that could change everything. Follow their journey as they navigate {challenges}. The stakes have never been higher.",
    "A legendary {entity} returns from the shadows. Now, an unlikely alliance is formed to {goal}. Their adventure is filled with betrayal, action, and unimaginable discoveries.",
    "Set against the backdrop of {setting}, a gripping tale of {theme} unfolds. A brilliant mind must race against time to solve the ultimate {conflict}. Every decision could be their last.",
    "After the mysterious disappearance of {target}, a restless {hero} dives into a dangerous game. They must confront their own demons while facing {danger}. The climax will leave you breathless."
]

words_for_templates = {
    "Space Odyssey": {"event": "stellar anomaly", "people": "astronauts", "action": "navigate an uncharted galaxy", "twist": "they are not alone", "world_state": "humanity lives on starships", "challenges": "black holes and alien politics", "entity": "ancient starfleet", "goal": "prevent a cosmic war", "setting": "a dying solar system", "theme": "survival and exploration", "conflict": "extinction event", "target": "a research colony", "hero": "rogue pilot", "danger": "a rogue AI"},
    "Zombie Apocalypse": {"event": "viral outbreak", "people": "survivors", "action": "find a safe haven", "twist": "the virus is mutating", "world_state": "the dead walk the earth", "challenges": "hordes of undead and ruthless gangs", "entity": "military warlord", "goal": "secure the last remaining cure", "setting": "the ruins of a metropolis", "theme": "desperation and humanity", "conflict": "infestation", "target": "a rescue convoy", "hero": "former medic", "danger": "infected beasts"},
    "Time Travel": {"event": "temporal rift", "people": "scientists", "action": "fix the timeline", "twist": "they erased their own past", "world_state": "time manipulation is illegal", "challenges": "paradoxes and time cops", "entity": "time-traveling assassin", "goal": "stop a historical disaster", "setting": "Victorian London and future Neo-Tokyo", "theme": "consequences and fate", "conflict": "time loop", "target": "the inventor of the time machine", "hero": "detective", "danger": "erasure from existence"},
    "Crime Empire": {"event": "mafia boss is assassinated", "people": "criminals", "action": "claim the throne", "twist": "it was an inside job", "world_state": "corrupt cops rule the city", "challenges": "gang wars and police raids", "entity": "underworld kingpin", "goal": "pull off the biggest heist in history", "setting": "the neon-lit streets of Miami", "theme": "loyalty and betrayal", "conflict": "gang war", "target": "a massive shipment of gold", "hero": "undercover agent", "danger": "ruthless hitmen"},
    "Monster Universe": {"event": "seismic disturbance", "people": "researchers", "action": "contain a giant beast", "twist": "there are more of them waking up", "world_state": "monsters are recognized as natural disasters", "challenges": "collapsing cities and military interference", "entity": "apex predator", "goal": "restore balance to nature", "setting": "a volcanic island", "theme": "man versus nature", "conflict": "titan clash", "target": "an ancient alpha titan", "hero": "paleontologist", "danger": "radioactive monsters"},
    "Alien Invasion": {"event": "massive UFO appears", "people": "soldiers", "action": "defend Earth", "twist": "the aliens are humans from the future", "world_state": "Earth is under martial law", "challenges": "superior alien technology", "entity": "alien commander", "goal": "infiltrate the mothership", "setting": "a besieged global capital", "theme": "resistance and courage", "conflict": "planetary siege", "target": "the president of Earth", "hero": "fighter pilot", "danger": "mind-controlling parasites"},
    "Ancient Kingdoms": {"event": "king is murdered", "people": "knights", "action": "find the true heir", "twist": "the heir is a peasant", "world_state": "magic is fading from the realm", "challenges": "dragons and dark sorcery", "entity": "dark lord", "goal": "reclaim the stolen kingdom", "setting": "a medieval castle", "theme": "honor and destiny", "conflict": "rebellion", "target": "the sacred relic", "hero": "exiled prince", "danger": "blood magic"},
    "Cyber World": {"event": "global network crash", "people": "hackers", "action": "reboot the system", "twist": "the AI has gained sentience", "world_state": "everyone is connected to a neural net", "challenges": "corporate security and digital viruses", "entity": "rogue supercomputer", "goal": "upload a kill virus", "setting": "a sprawling cyberpunk city", "theme": "technology and freedom", "conflict": "cyber warfare", "target": "the core database", "hero": "cyber-mercenary", "danger": "mind wiping software"},
    "Survival": {"event": "plane crash", "people": "passengers", "action": "survive the harsh winter", "twist": "they are being hunted", "world_state": "society has collapsed", "challenges": "starvation and freezing temperatures", "entity": "predatory pack of wolves", "goal": "reach civilization", "setting": "the frozen tundra", "theme": "endurance and instinct", "conflict": "starvation", "target": "a rescue beacon", "hero": "expert tracker", "danger": "the elements"},
    "Super Powers": {"event": "meteor strike", "people": "teenagers", "action": "learn to control their new powers", "twist": "their powers are killing them", "world_state": "superheroes are outlawed", "challenges": "government agents and rival mutants", "entity": "supervillain", "goal": "save the city from destruction", "setting": "a bustling metropolis", "theme": "responsibility and power", "conflict": "ideological war", "target": "a secret lab", "hero": "reluctant hero", "danger": "uncontrollable energy"},
    "Underwater Mystery": {"event": "submarine disappears", "people": "deep-sea divers", "action": "investigate the Marianas Trench", "twist": "they find an ancient submerged city", "world_state": "the oceans hold untold secrets", "challenges": "crushing pressure and sea monsters", "entity": "leviathan", "goal": "recover a lost artifact", "setting": "a high-tech underwater base", "theme": "discovery and terror", "conflict": "breach in the hull", "target": "a mysterious signal", "hero": "marine biologist", "danger": "abyssal creatures"},
    "Detective Stories": {"event": "bizarre murder", "people": "detectives", "action": "catch a serial killer", "twist": "the killer is one of them", "world_state": "crime is at an all-time high", "challenges": "false clues and corrupt politicians", "entity": "mastermind criminal", "goal": "solve the unsolvable case", "setting": "a rainy, noir city", "theme": "justice and truth", "conflict": "mind games", "target": "a missing witness", "hero": "private eye", "danger": "a deadly trap"}
}

films = []
film_id = 1

for cat in categories:
    num_films = random.randint(6, 10)
    for _ in range(num_films):
        t_comp = title_components[cat["name"]]
        title = f"{random.choice(t_comp[0])} {random.choice(t_comp[1])}"
        
        template = random.choice(desc_templates)
        desc = template.format(**words_for_templates[cat["name"]])
        
        rating = round(random.uniform(6.5, 9.9), 1)
        duration_h = random.randint(1, 3)
        duration_m = random.randint(0, 59)
        
        film = {
            "id": film_id,
            "category": {
                "id": cat["id"],
                "name": cat["name"],
                "slug": cat["slug"]
            },
            "title": title,
            "year": random.randint(1990, 2024),
            "director": random.choice(directors),
            "rating": str(rating),
            "duration": f"{duration_h}h {duration_m}m",
            "description": desc,
            "image": random.choice(images[cat["name"]]),
            "trailer": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "country": random.choice(countries),
            "actors": random.sample(actors_list, random.randint(4, 6)),
            "genre": random.sample(genres, random.randint(1, 3))
        }
        films.append(film)
        film_id += 1

output = {
    "categories": categories,
    "films": films
}

with open("c:/Users/Khudashkur/Desktop/CODING/movie_api/movies_data.json", "w") as f:
    json.dump(output, f, indent=4)

print("Data generated successfully.")
