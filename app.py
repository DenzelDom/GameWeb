from flask import Flask, render_template, request, redirect, url_for, jsonify, flash, session
import json
import os
from functools import wraps

app = Flask(__name__)
app.secret_key = "vaultplay_secret_2024"

GAMES_FILE = os.path.join(os.path.dirname(__file__), 'games.json')
ADMIN_PASSWORD = "admin123"  # Change this in production

def load_games():
    with open(GAMES_FILE, 'r') as f:
        return json.load(f)

def save_games(games):
    with open(GAMES_FILE, 'w') as f:
        json.dump(games, f, indent=2)

def get_next_id(games):
    if not games:
        return 1
    return max(g['id'] for g in games) + 1

def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get('admin_logged_in'):
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated

# ─── Public Routes ─────────────────────────────────────────────

@app.route('/')
def index():
    games = load_games()
    # Featured: top 4 by rating
    featured = sorted(games, key=lambda g: g['rating'], reverse=True)[:4]
    # Genre counts
    genre_counts = {}
    for g in games:
        genre_counts[g['genre']] = genre_counts.get(g['genre'], 0) + 1
    return render_template('index.html', featured=featured, total=len(games), genre_counts=genre_counts)

@app.route('/library')
def library():
    games = load_games()
    genre_filter = request.args.get('genre', '')
    platform_filter = request.args.get('platform', '')
    search = request.args.get('search', '').lower()
    sort_by = request.args.get('sort', 'rating')

    all_genres = sorted(set(g['genre'] for g in games))
    all_platforms = sorted(set(p for g in games for p in g['platform']))

    filtered = games
    if genre_filter:
        filtered = [g for g in filtered if g['genre'] == genre_filter]
    if platform_filter:
        filtered = [g for g in filtered if platform_filter in g['platform']]
    if search:
        filtered = [g for g in filtered if search in g['title'].lower() or search in g['genre'].lower() or search in g['developer'].lower()]

    if sort_by == 'rating':
        filtered = sorted(filtered, key=lambda g: g['rating'], reverse=True)
    elif sort_by == 'year':
        filtered = sorted(filtered, key=lambda g: g['release_year'], reverse=True)
    elif sort_by == 'title':
        filtered = sorted(filtered, key=lambda g: g['title'])

    return render_template('library.html', games=filtered, all_genres=all_genres,
                           all_platforms=all_platforms, genre_filter=genre_filter,
                           platform_filter=platform_filter, search=search, sort_by=sort_by)

@app.route('/game/<int:game_id>')
def game_detail(game_id):
    games = load_games()
    game = next((g for g in games if g['id'] == game_id), None)
    if not game:
        return render_template('404.html'), 404
    # Related: same genre
    related = [g for g in games if g['genre'] == game['genre'] and g['id'] != game_id][:3]
    return render_template('game_detail.html', game=game, related=related)

# ─── Admin Routes ───────────────────────────────────────────────

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        if request.form.get('password') == ADMIN_PASSWORD:
            session['admin_logged_in'] = True
            return redirect(url_for('admin_panel'))
        flash('Invalid password. Try again.', 'error')
    return render_template('admin_login.html')

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_logged_in', None)
    return redirect(url_for('index'))

@app.route('/admin')
@admin_required
def admin_panel():
    games = load_games()
    games_sorted = sorted(games, key=lambda g: g['id'])
    return render_template('admin.html', games=games_sorted)

@app.route('/admin/add', methods=['POST'])
@admin_required
def admin_add():
    games = load_games()
    tags_raw = request.form.get('tags', '')
    tags = [t.strip() for t in tags_raw.split(',') if t.strip()]
    platforms_raw = request.form.get('platform', '')
    platforms = [p.strip() for p in platforms_raw.split(',') if p.strip()]

    new_game = {
        "id": get_next_id(games),
        "title": request.form['title'],
        "genre": request.form['genre'],
        "developer": request.form['developer'],
        "publisher": request.form.get('publisher', ''),
        "release_year": int(request.form.get('release_year', 2024)),
        "rating": float(request.form.get('rating', 7.0)),
        "platform": platforms,
        "description": request.form.get('description', ''),
        "image_url": request.form.get('image_url', 'https://placehold.co/400x220/1a1a2e/00f5ff?text=Game&font=oswald'),
        "tags": tags,
        "playtime": request.form.get('playtime', 'Unknown'),
        "age_rating": request.form.get('age_rating', 'T')
    }
    games.append(new_game)
    save_games(games)
    flash(f'"{new_game["title"]}" added successfully!', 'success')
    return redirect(url_for('admin_panel'))

@app.route('/admin/delete/<int:game_id>', methods=['POST'])
@admin_required
def admin_delete(game_id):
    games = load_games()
    game = next((g for g in games if g['id'] == game_id), None)
    if game:
        games = [g for g in games if g['id'] != game_id]
        save_games(games)
        flash(f'"{game["title"]}" deleted successfully.', 'success')
    else:
        flash('Game not found.', 'error')
    return redirect(url_for('admin_panel'))

@app.route('/admin/edit/<int:game_id>', methods=['GET', 'POST'])
@admin_required
def admin_edit(game_id):
    games = load_games()
    game = next((g for g in games if g['id'] == game_id), None)
    if not game:
        flash('Game not found.', 'error')
        return redirect(url_for('admin_panel'))
    if request.method == 'POST':
        tags_raw = request.form.get('tags', '')
        tags = [t.strip() for t in tags_raw.split(',') if t.strip()]
        platforms_raw = request.form.get('platform', '')
        platforms = [p.strip() for p in platforms_raw.split(',') if p.strip()]
        game.update({
            "title": request.form['title'],
            "genre": request.form['genre'],
            "developer": request.form['developer'],
            "publisher": request.form.get('publisher', ''),
            "release_year": int(request.form.get('release_year', 2024)),
            "rating": float(request.form.get('rating', 7.0)),
            "platform": platforms,
            "description": request.form.get('description', ''),
            "image_url": request.form.get('image_url', game['image_url']),
            "tags": tags,
            "playtime": request.form.get('playtime', 'Unknown'),
            "age_rating": request.form.get('age_rating', 'T')
        })
        save_games(games)
        flash(f'"{game["title"]}" updated successfully!', 'success')
        return redirect(url_for('admin_panel'))
    return render_template('admin_edit.html', game=game)
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
