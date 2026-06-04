import random
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from movies.models import Category, Movie

class Command(BaseCommand):
    help = 'Seeds the database with categories and movies'

    def handle(self, *args, **kwargs):
        categories_data = [
            {"name": "Space Odyssey", "description": "Explore the vastness of the universe."},
            {"name": "Alien Invasion", "description": "They came from the stars."},
            {"name": "Cyber World", "description": "Dive into the digital frontier."},
            {"name": "Zombie Apocalypse", "description": "Survive the undead."},
            {"name": "Monster Universe", "description": "Witness the clash of titans."},
            {"name": "Ancient Kingdoms", "description": "Epic tales of forgotten empires."},
            {"name": "Detective Stories", "description": "Brilliant minds solving mysteries."},
            {"name": "Future Earth", "description": "Our world in the distant future."},
            {"name": "Parallel Worlds", "description": "Alternate realities exist."},
            {"name": "Underwater Mystery", "description": "Secrets of the deep ocean."},
            {"name": "Crime Empire", "description": "The dark underworld."},
            {"name": "Survival", "description": "Man against nature."}
        ]
        
        images = {
            "Space Odyssey": "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=800",
            "Alien Invasion": "https://images.unsplash.com/photo-1614728263952-84ea256f9679?w=800",
            "Cyber World": "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=800",
            "Zombie Apocalypse": "https://images.unsplash.com/photo-1509248961158-e54f6934749c?w=800",
            "Monster Universe": "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=800",
            "Ancient Kingdoms": "https://images.unsplash.com/photo-1533154683836-84ea7a0bc310?w=800",
            "Detective Stories": "https://images.unsplash.com/photo-1587391994645-5605d5a7d7b4?w=800",
            "Future Earth": "https://images.unsplash.com/photo-1515263487920-c751a0d668fc?w=800",
            "Parallel Worlds": "https://images.unsplash.com/photo-1518557984649-7b161c230cfa?w=800",
            "Underwater Mystery": "https://images.unsplash.com/photo-1582967788606-a171c1080cb0?w=800",
            "Crime Empire": "https://images.unsplash.com/photo-1509907573983-05fbdb4782bb?w=800",
            "Survival": "https://images.unsplash.com/photo-1454496522488-7a8e488e8606?w=800"
        }

        directors = ["Christopher Nolan", "Steven Spielberg", "Denis Villeneuve", "Ridley Scott", "James Cameron"]
        actors_list = ["Leonardo DiCaprio", "Matthew McConaughey", "Anne Hathaway", "Tom Hardy", "Charlize Theron", "Brad Pitt"]
        genres = ["Action", "Sci-Fi", "Drama", "Thriller", "Adventure", "Fantasy", "Mystery"]
        
        self.stdout.write('Clearing existing data...')
        Movie.objects.all().delete()
        Category.objects.all().delete()
        
        self.stdout.write('Creating categories and movies...')
        for cat_data in categories_data:
            category = Category.objects.create(
                name=cat_data["name"],
                slug=slugify(cat_data["name"]),
                description=cat_data["description"]
            )
            
            num_films = random.randint(6, 10)
            for i in range(num_films):
                Movie.objects.create(
                    category=category,
                    title=f"{category.name} Epic {i+1}",
                    year=random.randint(1990, 2024),
                    director=random.choice(directors),
                    rating=round(random.uniform(6.5, 9.9), 1),
                    duration=f"{random.randint(1, 3)}h {random.randint(0, 59)}m",
                    description=f"An amazing story in the {category.name} universe.",
                    image=images[category.name],
                    trailer="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
                    country="USA",
                    actors=random.sample(actors_list, random.randint(3, 5)),
                    genre=random.sample(genres, random.randint(1, 3))
                )
        
        self.stdout.write(self.style.SUCCESS('Successfully seeded database!'))
