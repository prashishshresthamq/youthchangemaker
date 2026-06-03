# Youth Changemakers Website

A Flask-based website for the Youth Changemakers Workshop — Partnerships for Peace program.

## Pages
- **Home** `/` — Hero, session previews, program values
- **Sessions** `/sessions` — All session recaps
- **Session Detail** `/session/<id>` — Full detail for each session
- **Gallery** `/gallery` — Photo gallery with session filters
- **About** `/about` — Program overview and values

## Setup

```bash
# 1. Create virtual environment
python3 -m venv venv
source venv/bin/activate      # Mac/Linux
venv\Scripts\activate         # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python app.py
```

Then open http://localhost:5000 in your browser.

## Adding photos to gallery
Place your images in `static/images/` and reference them in the gallery template (`templates/gallery.html`). Replace the placeholder divs with:
```html
<div class="gallery-item" data-session="session2">
  <img src="{{ url_for('static', filename='images/your-photo.jpg') }}" alt="Description">
  <div class="gallery-caption">Your caption here</div>
</div>
```

## Adding more sessions
Edit the `get_sessions()` function in `app.py` to add new session data.

## Deploying to Render
1. Push to GitHub
2. Create a new Web Service on render.com
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `gunicorn app:app`
5. Add `gunicorn` to requirements.txt
