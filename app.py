from flask import Flask, jsonify, request
from flask_cors import CORS
import json
import os
import random

app = Flask(__name__)
CORS(app)

# Load data
def load_data():
    with open('movies_data.json', 'r', encoding='utf-8') as f:
        return json.load(f)

# GET: Barcha categorylarni chiqaradi
@app.route('/api/categories', methods=['GET'])
def get_categories():
    data = load_data()
    return jsonify(data.get('categories', []))

# GET: Barcha filmlarni chiqaradi
@app.route('/api/films', methods=['GET'])
def get_films():
    data = load_data()
    return jsonify(data.get('films', []))

# GET: ID bo‘yicha bitta film
@app.route('/api/films/<int:film_id>', methods=['GET'])
def get_film(film_id):
    data = load_data()
    films = data.get('films', [])
    film = next((f for f in films if f['id'] == film_id), None)
    if film:
        return jsonify(film)
    return jsonify({"error": "Film not found"}), 404

# GET: Category bo‘yicha filmlar
@app.route('/api/category/<string:slug>', methods=['GET'])
def get_films_by_category(slug):
    data = load_data()
    films = data.get('films', [])
    category_films = [f for f in films if f.get('category', {}).get('slug') == slug]
    return jsonify(category_films)

# GET: Film nomidan qidiruv
@app.route('/api/search', methods=['GET'])
def search_films():
    query = request.args.get('q', '').lower()
    data = load_data()
    films = data.get('films', [])
    
    if not query:
        return jsonify([])
        
    result = [f for f in films if query in f['title'].lower()]
    return jsonify(result)

# GET: Tasodifiy film
@app.route('/api/random', methods=['GET'])
def get_random_film():
    data = load_data()
    films = data.get('films', [])
    if films:
        return jsonify(random.choice(films))
    return jsonify({"error": "No films available"}), 404

# GET: Reytingi eng baland filmlar
@app.route('/api/top-rated', methods=['GET'])
def get_top_rated():
    data = load_data()
    films = data.get('films', [])
    
    # Sort films by rating in descending order
    try:
        sorted_films = sorted(films, key=lambda x: float(x.get('rating', 0)), reverse=True)
    except ValueError:
        sorted_films = films
        
    return jsonify(sorted_films[:10])  # Return top 10

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
