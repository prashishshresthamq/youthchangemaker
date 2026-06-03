from flask import Flask, render_template, jsonify, redirect, url_for, request, flash
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import json, os, uuid
from datetime import datetime, date

app = Flask(__name__)
app.secret_key = 'yc-changemakers-secret-2025'

@app.template_filter('month_name')
def month_name_filter(month_num):
    months = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
    try:
        return months[int(month_num) - 1]
    except:
        return ''

# ── Flask-Login ───────────────────────────────────────────────────────────────
login_manager = LoginManager(app)
login_manager.login_view = 'admin_login'
login_manager.login_message = 'Please log in to access the admin panel.'

class User(UserMixin):
    def __init__(self, id, username, password_hash):
        self.id = id
        self.username = username
        self.password_hash = password_hash

USERS = {
    '1': User('1', 'admin', generate_password_hash('changemakers2025'))
}

@login_manager.user_loader
def load_user(user_id):
    return USERS.get(user_id)

# ── Data helpers ──────────────────────────────────────────────────────────────
DATA_DIR  = os.path.join(os.path.dirname(__file__), 'data')
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'static', 'uploads')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def load_json(filename, default):
    path = os.path.join(DATA_DIR, filename)
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return default

def save_json(filename, data):
    with open(os.path.join(DATA_DIR, filename), 'w') as f:
        json.dump(data, f, indent=2)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_newsletters():
    default = [
        {
            "id": "nl-session2",
            "title": "Session 2 — Building Peace From the Inside Out",
            "subject": "🕊️ Session 2 Recap: Building Peace From the Inside Out",
            "session_tag": "session2",
            "color": "#185FA5",
            "icon": "🕊️",
            "published": True,
            "created_at": "2025-01-01",
            "content": """
<div style="font-family:'DM Sans',sans-serif;max-width:640px;margin:0 auto;color:#1A1612;">

  <div style="background:#185FA5;border-radius:16px;padding:2.5rem 2rem 2rem;margin-bottom:1.5rem;position:relative;overflow:hidden;">
    <div style="display:inline-block;background:rgba(255,255,255,0.15);color:#fff;font-size:11px;font-weight:600;letter-spacing:1px;text-transform:uppercase;padding:4px 12px;border-radius:20px;margin-bottom:12px;">Session recap · Session 2</div>
    <h1 style="font-family:'Fraunces',serif;font-size:30px;font-weight:900;color:#fff;margin:0 0 8px;line-height:1.25;">Building Peace From the Inside Out</h1>
    <p style="color:rgba(255,255,255,0.75);font-size:14px;margin:0;">Partnerships for Peace — Training Session 2 highlights</p>
  </div>

  <div style="background:#E6F1FB;border-radius:16px;padding:1rem 1.25rem;margin-bottom:1.25rem;display:flex;gap:12px;align-items:flex-start;">
    <span style="font-size:22px;">🏆</span>
    <p style="margin:0;font-size:14px;line-height:1.6;color:#0C447C;"><strong>Celebrating our community!</strong> During check-in, two group nominations were shared — for the <strong>Young Achiever Create Change Award</strong> and the <strong>Achievement in Health Award</strong>. What a brilliant way to start the session!</p>
  </div>

  <div style="background:#fff;border:1px solid #e5e2db;border-radius:16px;padding:1.5rem;margin-bottom:1.25rem;">
    <div style="font-size:11px;font-weight:600;letter-spacing:1.2px;text-transform:uppercase;color:#378ADD;margin-bottom:8px;">Understanding Peace</div>
    <h2 style="font-family:'Fraunces',serif;font-size:19px;font-weight:700;margin:0 0 12px;">Positive vs Negative Peace</h2>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:1rem;">
      <div style="border-top:3px solid #1D9E75;padding:1rem;background:#f7f4ef;border-radius:8px;">
        <strong style="font-size:13px;">Positive peace</strong>
        <p style="font-size:13px;color:#5A5349;margin:6px 0 0;line-height:1.6;">The attitudes, institutions and structures that create and sustain peaceful societies — justice, equality, free media, hope, connection.</p>
      </div>
      <div style="border-top:3px solid #E24B4A;padding:1rem;background:#f7f4ef;border-radius:8px;">
        <strong style="font-size:13px;">Negative peace</strong>
        <p style="font-size:13px;color:#5A5349;margin:6px 0 0;line-height:1.6;">The absence of violence or fear of violence — no guns, no conflict, no homicide, no victims of abuse.</p>
      </div>
    </div>
  </div>

  <div style="background:#fff;border:1px solid #e5e2db;border-radius:16px;padding:1.5rem;margin-bottom:1.25rem;">
    <div style="font-size:11px;font-weight:600;letter-spacing:1.2px;text-transform:uppercase;color:#378ADD;margin-bottom:8px;">The 8 Pillars of Positive Peace</div>
    <h2 style="font-family:'Fraunces',serif;font-size:19px;font-weight:700;margin:0 0 12px;">What holds a peaceful society together</h2>
    <p style="font-size:13px;color:#5A5349;margin:0 0 12px;">Like strings in a net — if one pillar weakens, the whole structure is at risk.</p>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;">
      <div style="background:#f7f4ef;border-radius:8px;padding:10px 12px;font-size:13px;">🏛️ Well-functioning government</div>
      <div style="background:#f7f4ef;border-radius:8px;padding:10px 12px;font-size:13px;">⚖️ Equitable distribution of resources</div>
      <div style="background:#f7f4ef;border-radius:8px;padding:10px 12px;font-size:13px;">📰 Free flow of information &amp; education</div>
      <div style="background:#f7f4ef;border-radius:8px;padding:10px 12px;font-size:13px;">🤝 Good relationships with neighbours</div>
      <div style="background:#f7f4ef;border-radius:8px;padding:10px 12px;font-size:13px;">🧠 High levels of human capital</div>
      <div style="background:#f7f4ef;border-radius:8px;padding:10px 12px;font-size:13px;">🛡️ Acceptance of the rights of others</div>
      <div style="background:#f7f4ef;border-radius:8px;padding:10px 12px;font-size:13px;">💰 Low levels of corruption</div>
      <div style="background:#f7f4ef;border-radius:8px;padding:10px 12px;font-size:13px;">📈 Sound business environment</div>
    </div>
  </div>

  <div style="background:#fff;border:1px solid #e5e2db;border-radius:16px;padding:1.5rem;margin-bottom:1.25rem;">
    <div style="font-size:11px;font-weight:600;letter-spacing:1.2px;text-transform:uppercase;color:#378ADD;margin-bottom:8px;">Asset-Based Community Development (ABCD)</div>
    <h2 style="font-family:'Fraunces',serif;font-size:19px;font-weight:700;margin:0 0 12px;">Your community already has what it needs</h2>
    <p style="font-size:13px;color:#5A5349;margin:0 0 14px;">ABCD focuses on strengths and assets — not deficits. Local people are the experts.</p>
    <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:14px;">
      <div style="background:#f7f4ef;border-radius:8px;padding:10px;text-align:center;font-size:12px;">👤 <strong>Individuals</strong><br><span style="color:#9A9188;">Skills &amp; talents</span></div>
      <div style="background:#f7f4ef;border-radius:8px;padding:10px;text-align:center;font-size:12px;">👥 <strong>Associations</strong><br><span style="color:#9A9188;">Clubs &amp; groups</span></div>
      <div style="background:#f7f4ef;border-radius:8px;padding:10px;text-align:center;font-size:12px;">🏫 <strong>Institutions</strong><br><span style="color:#9A9188;">Schools &amp; services</span></div>
      <div style="background:#f7f4ef;border-radius:8px;padding:10px;text-align:center;font-size:12px;">📍 <strong>Physical</strong><br><span style="color:#9A9188;">Spaces &amp; resources</span></div>
      <div style="background:#f7f4ef;border-radius:8px;padding:10px;text-align:center;font-size:12px;">💼 <strong>Economic</strong><br><span style="color:#9A9188;">Businesses</span></div>
      <div style="background:#f7f4ef;border-radius:8px;padding:10px;text-align:center;font-size:12px;">🎨 <strong>Cultural</strong><br><span style="color:#9A9188;">Heritage &amp; practices</span></div>
    </div>
    <div style="background:#f7f4ef;border-left:3px solid #378ADD;padding:11px 15px;border-radius:0 8px 8px 0;">
      <em style="font-size:14px;">"Separation creates conflict — connecting assets is how communities thrive together."</em>
    </div>
  </div>

  <div style="background:#fff;border:1px solid #e5e2db;border-radius:16px;padding:1.5rem;margin-bottom:1.25rem;">
    <div style="font-size:11px;font-weight:600;letter-spacing:1.2px;text-transform:uppercase;color:#378ADD;margin-bottom:8px;">Individual Assets — The 3 Gifts</div>
    <h2 style="font-family:'Fraunces',serif;font-size:19px;font-weight:700;margin:0 0 12px;">What you bring to your community</h2>
    <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;">
      <div style="background:#E6F1FB;border-radius:12px;padding:1rem;text-align:center;">
        <div style="font-size:28px;margin-bottom:6px;">💡</div>
        <strong style="font-size:13px;">Gift of the Head</strong>
        <p style="font-size:12px;color:#5A5349;margin:4px 0 0;">Things I know about</p>
      </div>
      <div style="background:#EAF3DE;border-radius:12px;padding:1rem;text-align:center;">
        <div style="font-size:28px;margin-bottom:6px;">🛠️</div>
        <strong style="font-size:13px;">Gift of the Hand</strong>
        <p style="font-size:12px;color:#5A5349;margin:4px 0 0;">Skills &amp; practical contributions</p>
      </div>
      <div style="background:#FBEAF0;border-radius:12px;padding:1rem;text-align:center;">
        <div style="font-size:28px;margin-bottom:6px;">❤️</div>
        <strong style="font-size:13px;">Gift of the Heart</strong>
        <p style="font-size:12px;color:#5A5349;margin:4px 0 0;">Things I care deeply about</p>
      </div>
    </div>
  </div>

  <div style="background:#042C53;border-radius:16px;padding:1.5rem;text-align:center;margin-bottom:1.25rem;">
    <p style="color:rgba(255,255,255,0.8);font-size:14px;margin:0;line-height:1.6;font-style:italic;">Reflect before next session: How can we solve our community's challenges using the resources and assets we already have?</p>
  </div>
</div>
"""
        },
        {
            "id": "nl-session3",
            "title": "Session 3 — Leading From Within",
            "subject": "🧘 Session 3 Recap: Leading From Within",
            "session_tag": "session3",
            "color": "#7B3FA0",
            "icon": "🧘",
            "published": True,
            "created_at": "2025-01-08",
            "content": """
<div style="font-family:'DM Sans',sans-serif;max-width:640px;margin:0 auto;color:#1A1612;">

  <div style="background:linear-gradient(135deg,#4A1A6E,#7B3FA0);border-radius:16px;padding:2.5rem 2rem 2rem;margin-bottom:1.5rem;">
    <div style="display:inline-block;background:rgba(255,255,255,0.15);color:#fff;font-size:11px;font-weight:600;letter-spacing:1px;text-transform:uppercase;padding:4px 12px;border-radius:20px;margin-bottom:12px;">Session recap · Session 3</div>
    <h1 style="font-family:'Fraunces',serif;font-size:30px;font-weight:900;color:#fff;margin:0 0 8px;line-height:1.25;">Leading From Within</h1>
    <p style="color:rgba(255,255,255,0.75);font-size:14px;margin:0;">Mindfulness &amp; Survey Design — Training Session 3 highlights</p>
  </div>

  <div style="background:#F3EAF9;border-left:3px solid #7B3FA0;border-radius:0 16px 16px 0;padding:1.1rem 1.4rem;margin-bottom:1.25rem;">
    <p style="margin:0;font-size:14px;line-height:1.7;color:#3D1060;font-style:italic;"><strong style="font-style:normal;">Check-in question:</strong> "What strengths, assets, and opportunities exist in your local community that you may have overlooked?"</p>
  </div>

  <div style="background:#fff;border:1px solid #e5e2db;border-radius:16px;padding:1.5rem;margin-bottom:1.25rem;">
    <div style="font-size:11px;font-weight:600;letter-spacing:1.2px;text-transform:uppercase;color:#7B3FA0;margin-bottom:8px;">Starting with Yourself</div>
    <h2 style="font-family:'Fraunces',serif;font-size:19px;font-weight:700;margin:0 0 10px;">What does it mean to be a leader?</h2>
    <div style="background:#F3EAF9;border-left:3px solid #7B3FA0;padding:11px 15px;border-radius:0 8px 8px 0;margin-bottom:12px;">
      <em style="font-size:14px;color:#1A1612;">"Leadership begins with awareness — not with a position, not with a title."</em>
    </div>
    <p style="font-size:14px;color:#5A5349;line-height:1.7;margin:0;">Mindfulness, gratitude, and self-care help us become more present, grounded, and aware. Managing our own energy is the foundation of effective leadership.</p>
  </div>

  <div style="background:#fff;border:1px solid #e5e2db;border-radius:16px;padding:1.5rem;margin-bottom:1.25rem;">
    <div style="font-size:11px;font-weight:600;letter-spacing:1.2px;text-transform:uppercase;color:#7B3FA0;margin-bottom:8px;">Key Concepts of Mindfulness</div>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:8px;">
      <div style="background:#F3EAF9;border-radius:8px;padding:10px;text-align:center;font-size:12px;">🕐 <strong>Present Moment Awareness</strong></div>
      <div style="background:#F3EAF9;border-radius:8px;padding:10px;text-align:center;font-size:12px;">⚖️ <strong>Non-Judgement</strong></div>
      <div style="background:#F3EAF9;border-radius:8px;padding:10px;text-align:center;font-size:12px;">❤️ <strong>Acceptance &amp; Curiosity</strong></div>
      <div style="background:#F3EAF9;border-radius:8px;padding:10px;text-align:center;font-size:12px;">🙏 <strong>Compassion</strong></div>
      <div style="background:#F3EAF9;border-radius:8px;padding:10px;text-align:center;font-size:12px;">🍃 <strong>Letting Go</strong></div>
      <div style="background:#F3EAF9;border-radius:8px;padding:10px;text-align:center;font-size:12px;">🎯 <strong>Intentionality</strong></div>
      <div style="background:#F3EAF9;border-radius:8px;padding:10px;text-align:center;font-size:12px;grid-column:span 2;">🫀 <strong>Embodiment</strong> — not just thinking about the moment, but feeling it</div>
    </div>
  </div>

  <div style="background:#fff;border:1px solid #e5e2db;border-radius:16px;padding:1.5rem;margin-bottom:1.25rem;">
    <div style="font-size:11px;font-weight:600;letter-spacing:1.2px;text-transform:uppercase;color:#7B3FA0;margin-bottom:8px;">Survey Design in the Social Sciences</div>
    <h2 style="font-family:'Fraunces',serif;font-size:19px;font-weight:700;margin:0 0 12px;">Our Community Peace Survey</h2>
    <p style="font-size:13px;color:#5A5349;margin:0 0 12px;">We designed a 10-question survey using a Likert scale (1–6) to measure peace in our community. Questions 1–8 are rated, questions 9–10 are open-ended.</p>
    <div style="display:flex;flex-direction:column;gap:8px;">
      <div style="background:#F3EAF9;border-radius:8px;padding:10px 14px;display:flex;gap:10px;"><span style="background:#7B3FA0;color:#fff;border-radius:50%;width:22px;height:22px;display:flex;align-items:center;justify-content:center;font-size:11px;flex-shrink:0;">1</span><span style="font-size:13px;">Satisfied with access to public services (healthcare, education, housing)</span></div>
      <div style="background:#F3EAF9;border-radius:8px;padding:10px 14px;display:flex;gap:10px;"><span style="background:#7B3FA0;color:#fff;border-radius:50%;width:22px;height:22px;display:flex;align-items:center;justify-content:center;font-size:11px;flex-shrink:0;">2</span><span style="font-size:13px;">Community becoming more fair in providing access for everyone</span></div>
      <div style="background:#F3EAF9;border-radius:8px;padding:10px 14px;display:flex;gap:10px;"><span style="background:#7B3FA0;color:#fff;border-radius:50%;width:22px;height:22px;display:flex;align-items:center;justify-content:center;font-size:11px;flex-shrink:0;">3</span><span style="font-size:13px;">Community values honest, respectful and transparent communication</span></div>
      <div style="background:#F3EAF9;border-radius:8px;padding:10px 14px;display:flex;gap:10px;"><span style="background:#7B3FA0;color:#fff;border-radius:50%;width:22px;height:22px;display:flex;align-items:center;justify-content:center;font-size:11px;flex-shrink:0;">4</span><span style="font-size:13px;">Social connection and support affects individual success</span></div>
      <div style="background:#F3EAF9;border-radius:8px;padding:10px 14px;display:flex;gap:10px;"><span style="background:#7B3FA0;color:#fff;border-radius:50%;width:22px;height:22px;display:flex;align-items:center;justify-content:center;font-size:11px;flex-shrink:0;">9</span><span style="font-size:13px;font-style:italic;">If you could change one thing about your community to create peace and harmony, what would it be?</span></div>
      <div style="background:#F3EAF9;border-radius:8px;padding:10px 14px;display:flex;gap:10px;"><span style="background:#7B3FA0;color:#fff;border-radius:50%;width:22px;height:22px;display:flex;align-items:center;justify-content:center;font-size:11px;flex-shrink:0;">10</span><span style="font-size:13px;font-style:italic;">Which social issues do you think change-makers should prioritise most?</span></div>
    </div>
  </div>

  <div style="background:#2D0B4E;border-radius:16px;padding:1.5rem;text-align:center;margin-bottom:1.25rem;">
    <p style="color:rgba(255,255,255,0.8);font-size:14px;margin:0;line-height:1.6;font-style:italic;">Reflect before next session: How do you manage your energy? What does being present and gentle with yourself look like for you?</p>
  </div>
</div>
"""
        },
        {
            "id": "nl-session4",
            "title": "Session 4 — Seeing What's Possible",
            "subject": "🌱 Session 4 Recap: Seeing What's Possible",
            "session_tag": "session4",
            "color": "#0F6E56",
            "icon": "🌱",
            "published": True,
            "created_at": "2025-01-15",
            "content": """
<div style="font-family:'DM Sans',sans-serif;max-width:640px;margin:0 auto;color:#1A1612;">

  <div style="background:#0F6E56;border-radius:16px;padding:2.5rem 2rem 2rem;margin-bottom:1.5rem;position:relative;overflow:hidden;">
    <div style="display:inline-block;background:rgba(255,255,255,0.15);color:#fff;font-size:11px;font-weight:600;letter-spacing:1px;text-transform:uppercase;padding:4px 12px;border-radius:20px;margin-bottom:12px;">Session recap · Session 4</div>
    <h1 style="font-family:'Fraunces',serif;font-size:30px;font-weight:900;color:#fff;margin:0 0 8px;line-height:1.25;">Seeing What's Possible</h1>
    <p style="color:rgba(255,255,255,0.75);font-size:14px;margin:0;">Appreciative Inquiry — Training Session 4 highlights</p>
  </div>

  <div style="background:#f7f4ef;border-left:3px solid #1D9E75;border-radius:0 16px 16px 0;padding:1.1rem 1.4rem;margin-bottom:1.25rem;">
    <p style="margin:0;font-size:15px;line-height:1.7;color:#1A1612;">This week's session challenged us to shift our lens — from what's broken in our communities, to what's already working and what could be. Welcome to the world of <strong>Appreciative Inquiry</strong>.</p>
  </div>

  <div style="background:#fff;border:1px solid #e5e2db;border-radius:16px;padding:1.5rem;margin-bottom:1.25rem;">
    <div style="font-size:11px;font-weight:600;letter-spacing:1.2px;text-transform:uppercase;color:#1D9E75;margin-bottom:8px;">This Week's Big Question</div>
    <h2 style="font-family:'Fraunces',serif;font-size:19px;font-weight:700;margin:0 0 10px;">What does your community look like at its best?</h2>
    <p style="font-size:14px;color:#5A5349;line-height:1.7;margin:0 0 12px;">When we only look for problems, we get a world full of problems. The questions we ask shape the answers we find.</p>
  </div>

  <div style="display:grid;grid-template-columns:1fr 1fr;gap:1rem;margin-bottom:1.25rem;">
    <div style="background:#fff;border:1px solid #e5e2db;border-radius:16px;padding:1.25rem;">
      <div style="background:#FCEBEB;border-radius:50%;width:36px;height:36px;display:flex;align-items:center;justify-content:center;font-size:18px;margin-bottom:8px;">⚠️</div>
      <strong style="font-size:13px;">Problem-Solving Focus</strong>
      <ul style="margin:8px 0 0;padding-left:16px;font-size:13px;color:#5A5349;line-height:1.8;">
        <li>What's the biggest problem here?</li>
        <li>What is wrong with our community?</li>
        <li>What problems can we fix?</li>
        <li>What are the needs of our community?</li>
      </ul>
    </div>
    <div style="background:#fff;border:1.5px solid #1D9E75;border-radius:16px;padding:1.25rem;">
      <div style="background:#E1F5EE;border-radius:50%;width:36px;height:36px;display:flex;align-items:center;justify-content:center;font-size:18px;margin-bottom:8px;">⭐</div>
      <strong style="font-size:13px;">Appreciative Inquiry Focus</strong>
      <ul style="margin:8px 0 0;padding-left:16px;font-size:13px;color:#0F6E56;line-height:1.8;">
        <li>Appreciates what you already have</li>
        <li>Imagines what can be</li>
        <li>Creates what will be</li>
        <li>Builds on successes and dreams</li>
      </ul>
    </div>
  </div>

  <div style="background:#E1F5EE;border-radius:16px;padding:1.25rem 1.5rem;margin-bottom:1.25rem;">
    <div style="font-size:11px;font-weight:600;letter-spacing:1.2px;text-transform:uppercase;color:#1D9E75;margin-bottom:10px;">Try Asking Instead — Reframing the Questions</div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;">
      <div style="background:rgba(255,255,255,0.6);border-left:2px solid #5DCAA5;border-radius:0 8px 8px 0;padding:10px 12px;font-size:13px;font-style:italic;">"What possibilities exist that we haven't yet considered?"</div>
      <div style="background:rgba(255,255,255,0.6);border-left:2px solid #5DCAA5;border-radius:0 8px 8px 0;padding:10px 12px;font-size:13px;font-style:italic;">"What are the strengths and assets of our community?"</div>
      <div style="background:rgba(255,255,255,0.6);border-left:2px solid #5DCAA5;border-radius:0 8px 8px 0;padding:10px 12px;font-size:13px;font-style:italic;">"What do you value most about where you live?"</div>
      <div style="background:rgba(255,255,255,0.6);border-left:2px solid #5DCAA5;border-radius:0 8px 8px 0;padding:10px 12px;font-size:13px;font-style:italic;">"What has worked well in the past?"</div>
    </div>
  </div>

  <div style="background:#fff;border:1px solid #e5e2db;border-radius:16px;padding:1.5rem;margin-bottom:1.25rem;">
    <div style="font-size:11px;font-weight:600;letter-spacing:1.2px;text-transform:uppercase;color:#1D9E75;margin-bottom:8px;">Key Takeaways</div>
    <div style="display:flex;flex-direction:column;gap:10px;">
      <div style="display:flex;gap:10px;align-items:flex-start;"><div style="background:#E1F5EE;border-radius:50%;width:28px;height:28px;display:flex;align-items:center;justify-content:center;flex-shrink:0;font-size:14px;">❤️</div><span style="font-size:14px;line-height:1.6;">Appreciative Inquiry empowers individuals and communities to create change from within — not from outside experts telling you what's wrong.</span></div>
      <div style="display:flex;gap:10px;align-items:flex-start;"><div style="background:#E1F5EE;border-radius:50%;width:28px;height:28px;display:flex;align-items:center;justify-content:center;flex-shrink:0;font-size:14px;">⬆️</div><span style="font-size:14px;line-height:1.6;">It's not about ignoring problems. It's about doing more of what works, not just less of what doesn't.</span></div>
      <div style="display:flex;gap:10px;align-items:flex-start;"><div style="background:#E1F5EE;border-radius:50%;width:28px;height:28px;display:flex;align-items:center;justify-content:center;flex-shrink:0;font-size:14px;">🗺️</div><span style="font-size:14px;line-height:1.6;">Next week, we take this thinking further — we'll be going out to explore real community projects together!</span></div>
    </div>
  </div>

  <div style="background:#085041;border-radius:16px;padding:1.5rem;text-align:center;margin-bottom:1.25rem;">
    <p style="color:rgba(255,255,255,0.8);font-size:14px;margin:0;line-height:1.6;font-style:italic;">Reflect before next session: What do you value most about your community? What brought you here today?</p>
  </div>
</div>
"""
        }
    ]
    return load_json('newsletters.json', default)

def get_gallery():
    return load_json('gallery.json', [])

def get_events():
    return load_json('events.json', [])

# ── Public routes ─────────────────────────────────────────────────────────────
@app.route('/')
def index():
    newsletters = [n for n in get_newsletters() if n.get('published', True)]
    return render_template('index.html', newsletters=newsletters)

@app.route('/newsletters')
def newsletters():
    items = [n for n in get_newsletters() if n.get('published', True)]
    return render_template('newsletters.html', newsletters=items)

@app.route('/newsletters/<nl_id>')
def newsletter_detail(nl_id):
    all_nl = get_newsletters()
    nl = next((x for x in all_nl if x['id'] == nl_id and x.get('published', True)), None)
    if not nl:
        return "Newsletter not found", 404
    others = [x for x in all_nl if x['id'] != nl_id and x.get('published', True)]
    return render_template('newsletter_detail.html', newsletter=nl, others=others)

@app.route('/gallery')
def gallery():
    return render_template('gallery.html', items=get_gallery())

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/events')
def events():
    today = date.today().isoformat()
    all_events = [e for e in get_events() if e.get('published', True)]
    upcoming = sorted([e for e in all_events if e.get('date','') >= today], key=lambda e: e.get('date',''))
    past = sorted([e for e in all_events if e.get('date','') < today], key=lambda e: e.get('date',''), reverse=True)
    return render_template('events.html', upcoming=upcoming, past=past)

@app.route('/events/<event_id>')
def event_detail(event_id):
    e = next((x for x in get_events() if x['id'] == event_id and x.get('published', True)), None)
    if not e:
        return "Event not found", 404
    return render_template('event_detail.html', event=e)

# ── Admin Auth ────────────────────────────────────────────────────────────────
@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if current_user.is_authenticated:
        return redirect(url_for('admin_dashboard'))
    if request.method == 'POST':
        username = request.form.get('username','').strip()
        password = request.form.get('password','')
        user = next((u for u in USERS.values() if u.username == username), None)
        if user and check_password_hash(user.password_hash, password):
            login_user(user, remember=request.form.get('remember'))
            flash('Welcome back!', 'success')
            return redirect(request.args.get('next') or url_for('admin_dashboard'))
        flash('Invalid username or password.', 'error')
    return render_template('admin/login.html')

@app.route('/admin/logout')
@login_required
def admin_logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('admin_login'))

# ── Admin Dashboard ───────────────────────────────────────────────────────────
@app.route('/admin')
@login_required
def admin_dashboard():
    newsletters = get_newsletters()
    gallery = get_gallery()
    events = get_events()
    today = date.today().isoformat()
    upcoming_events = [e for e in events if e.get('date','') >= today]
    return render_template('admin/dashboard.html',
        newsletters=newsletters, gallery=gallery, events=events,
        newsletter_count=len(newsletters),
        gallery_count=len(gallery),
        event_count=len(events),
        upcoming_event_count=len(upcoming_events),
        published_newsletters=sum(1 for n in newsletters if n.get('published')),
    )

# ── Admin Newsletters ─────────────────────────────────────────────────────────
@app.route('/admin/newsletters')
@login_required
def admin_newsletters():
    return render_template('admin/newsletters.html', newsletters=get_newsletters())

@app.route('/admin/newsletters/new', methods=['GET', 'POST'])
@login_required
def admin_newsletter_new():
    if request.method == 'POST':
        nls = get_newsletters()
        nls.append({
            'id': uuid.uuid4().hex[:8],
            'title': request.form.get('title',''),
            'subject': request.form.get('subject',''),
            'session_tag': request.form.get('session_tag',''),
            'color': request.form.get('color','#185FA5'),
            'icon': request.form.get('icon','📰'),
            'content': request.form.get('content',''),
            'published': 'published' in request.form,
            'created_at': datetime.now().strftime('%Y-%m-%d'),
        })
        save_json('newsletters.json', nls)
        flash('Newsletter created!', 'success')
        return redirect(url_for('admin_newsletters'))
    return render_template('admin/newsletter_form.html', newsletter=None, action='New')

@app.route('/admin/newsletters/<nl_id>/edit', methods=['GET', 'POST'])
@login_required
def admin_newsletter_edit(nl_id):
    nls = get_newsletters()
    nl = next((x for x in nls if x['id'] == nl_id), None)
    if not nl:
        flash('Newsletter not found.', 'error')
        return redirect(url_for('admin_newsletters'))
    if request.method == 'POST':
        nl.update({
            'title': request.form.get('title',''),
            'subject': request.form.get('subject',''),
            'session_tag': request.form.get('session_tag',''),
            'color': request.form.get('color','#185FA5'),
            'icon': request.form.get('icon','📰'),
            'content': request.form.get('content',''),
            'published': 'published' in request.form,
        })
        save_json('newsletters.json', nls)
        flash('Newsletter updated!', 'success')
        return redirect(url_for('admin_newsletters'))
    return render_template('admin/newsletter_form.html', newsletter=nl, action='Edit')

@app.route('/admin/newsletters/<nl_id>/delete', methods=['POST'])
@login_required
def admin_newsletter_delete(nl_id):
    nls = [n for n in get_newsletters() if n['id'] != nl_id]
    save_json('newsletters.json', nls)
    flash('Newsletter deleted.', 'info')
    return redirect(url_for('admin_newsletters'))

# ── Admin Gallery ─────────────────────────────────────────────────────────────
@app.route('/admin/gallery')
@login_required
def admin_gallery():
    return render_template('admin/gallery.html', items=get_gallery())

@app.route('/admin/gallery/upload', methods=['POST'])
@login_required
def admin_gallery_upload():
    gallery = get_gallery()
    files = request.files.getlist('photos')
    session_tag = request.form.get('session_tag','')
    caption = request.form.get('caption','')
    uploaded = 0
    for file in files:
        if file and allowed_file(file.filename):
            ext = file.filename.rsplit('.', 1)[1].lower()
            filename = f"{uuid.uuid4().hex}.{ext}"
            file.save(os.path.join(UPLOAD_FOLDER, filename))
            gallery.append({
                'id': uuid.uuid4().hex[:8],
                'filename': filename,
                'caption': caption,
                'session_tag': session_tag,
                'uploaded_at': datetime.now().strftime('%Y-%m-%d %H:%M'),
            })
            uploaded += 1
    save_json('gallery.json', gallery)
    flash(f'{uploaded} photo(s) uploaded successfully!', 'success')
    return redirect(url_for('admin_gallery'))

@app.route('/admin/gallery/<item_id>/delete', methods=['POST'])
@login_required
def admin_gallery_delete(item_id):
    gallery = get_gallery()
    item = next((x for x in gallery if x['id'] == item_id), None)
    if item:
        fpath = os.path.join(UPLOAD_FOLDER, item['filename'])
        if os.path.exists(fpath):
            os.remove(fpath)
    gallery = [x for x in gallery if x['id'] != item_id]
    save_json('gallery.json', gallery)
    flash('Photo deleted.', 'info')
    return redirect(url_for('admin_gallery'))

# ── Admin Events ──────────────────────────────────────────────────────────────
@app.route('/admin/events')
@login_required
def admin_events():
    today = date.today().isoformat()
    all_events = sorted(get_events(), key=lambda e: e.get('date',''))
    return render_template('admin/events.html', events=all_events, today=today)

@app.route('/admin/events/new', methods=['GET', 'POST'])
@login_required
def admin_event_new():
    if request.method == 'POST':
        events = get_events()
        events.append({
            'id': uuid.uuid4().hex[:8],
            'title': request.form.get('title',''),
            'description': request.form.get('description',''),
            'date': request.form.get('date',''),
            'time': request.form.get('time',''),
            'end_time': request.form.get('end_time',''),
            'location': request.form.get('location',''),
            'location_url': request.form.get('location_url',''),
            'category': request.form.get('category','workshop'),
            'color': request.form.get('color','#D4522A'),
            'icon': request.form.get('icon','📅'),
            'capacity': request.form.get('capacity',''),
            'register_url': request.form.get('register_url',''),
            'published': 'published' in request.form,
            'created_at': datetime.now().strftime('%Y-%m-%d'),
        })
        save_json('events.json', events)
        flash('Event created!', 'success')
        return redirect(url_for('admin_events'))
    return render_template('admin/event_form.html', event=None, action='New')

@app.route('/admin/events/<event_id>/edit', methods=['GET', 'POST'])
@login_required
def admin_event_edit(event_id):
    events = get_events()
    e = next((x for x in events if x['id'] == event_id), None)
    if not e:
        flash('Event not found.', 'error')
        return redirect(url_for('admin_events'))
    if request.method == 'POST':
        e.update({
            'title': request.form.get('title',''),
            'description': request.form.get('description',''),
            'date': request.form.get('date',''),
            'time': request.form.get('time',''),
            'end_time': request.form.get('end_time',''),
            'location': request.form.get('location',''),
            'location_url': request.form.get('location_url',''),
            'category': request.form.get('category','workshop'),
            'color': request.form.get('color','#D4522A'),
            'icon': request.form.get('icon','📅'),
            'capacity': request.form.get('capacity',''),
            'register_url': request.form.get('register_url',''),
            'published': 'published' in request.form,
        })
        save_json('events.json', events)
        flash('Event updated!', 'success')
        return redirect(url_for('admin_events'))
    return render_template('admin/event_form.html', event=e, action='Edit')

@app.route('/admin/events/<event_id>/delete', methods=['POST'])
@login_required
def admin_event_delete(event_id):
    events = [e for e in get_events() if e['id'] != event_id]
    save_json('events.json', events)
    flash('Event deleted.', 'info')
    return redirect(url_for('admin_events'))

if __name__ == '__main__':
    app.run(debug=True)
