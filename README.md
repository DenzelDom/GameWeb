# 🎮 VAULTPLAY — Gaming Library Website

A multipage gaming library website built with **Python (Flask)** + **HTML/CSS**.  
Dark cyberpunk aesthetic, fully functional admin panel, filterable game library.

---

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install flask
```

### 2. Run the server
```bash
python app.py
```

### 3. Open in browser
```
http://localhost:5000
```

---

## 📄 Pages

| Page | URL | Description |
|------|-----|-------------|
| **Home** | `/` | Hero, featured games, genre overview |
| **Library** | `/library` | Browse all games with filters & search |
| **Game Detail** | `/game/<id>` | Full info: rating, genre, platforms, tags |
| **Admin Login** | `/admin/login` | Password-protected admin access |
| **Admin Panel** | `/admin` | Add, edit, delete game records |

---

## ⚙️ Admin Access

1. Scroll to the **bottom of any page** → click **"⚙ ADMIN PANEL"**  
2. Default password: `admin123`  
3. Change it in `app.py` → `ADMIN_PASSWORD = "your_password"`

### Admin Features:
- ➕ Add new games (title, genre, developer, rating, platforms, tags, description, etc.)
- ✎ Edit any existing game record
- ✕ Delete games (with confirmation prompt)
- 📊 Live stats dashboard (total games, avg rating, genre count)
- 🔍 Filter games by title in the records table

---

## 📁 File Structure

```
gaming_library/
├── app.py              # Flask backend & all routes
├── games.json          # Game database (auto-updated by admin)
├── requirements.txt    # Python dependencies
├── README.md
├── static/
│   └── style.css       # Full CSS (cyberpunk dark theme)
└── templates/
    ├── base.html        # Nav + footer (shared layout)
    ├── index.html       # Home page
    ├── library.html     # Game listing with filters
    ├── game_detail.html # Individual game page
    ├── admin_login.html # Admin login
    ├── admin.html       # Admin panel (add/delete/edit)
    ├── admin_edit.html  # Edit game form
    └── 404.html         # Not found page
```

---

## 🎮 Pre-loaded Games (12)

Elden Ring · Cyberpunk 2077 · Hades · The Witcher 3 · Hollow Knight  
Red Dead Redemption 2 · Celeste · God of War · Stardew Valley  
Sekiro · Disco Elysium · Minecraft

---

## 🎨 Design

- **Theme**: Dark cyberpunk / retro-futuristic
- **Fonts**: Bebas Neue (display) · Rajdhani (body) · Share Tech Mono (code/labels)
- **Colors**: Electric Cyan `#00f5ff` · Neon Magenta `#ff00aa` · Gold `#ffd700`
- **Features**: Animated grid hero, scan-line effects, noise overlay, ticker strip, glowing cards
