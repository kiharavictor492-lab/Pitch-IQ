"""
football_bot/config.py
=======================
Fill in your credentials below before running.
Only ONE free API key needed (football-data.org).
"""

# ─── Telegram ────────────────────────────────────────────────────────────────
TELEGRAM_BOT_TOKEN = "8257518569:AAH2n2SkoW4f_kelcqokNVM7cb2cL5JOscM"  # From @BotFather
FREE_CHANNEL_ID    = "@PitchIQ"                                        # e.g. @FootballFreeTips
BOT_USERNAME       = "PitchIQ_Bot"                                     # WITHOUT @ e.g. "PitchIQBot"
#VIP_CHANNEL_ID     = "@pitchIQ_vip"                                   # e.g. @FootballVIPTips
ADMIN_CHAT_IDS     = [8225041564]                                      # Your Telegram numeric user ID

# ─── football-data.org (FREE key) ────────────────────────────────────────────
# Free tier covers: PL, BL1, SA, PD, FL1, CL, EL, WC, EC and more
FOOTBALL_DATA_ORG_KEY = "625f3bda19c04ee7a5963d12b9219032"

# ─── Leagues to track (football-data.org competition codes) ──────────────────
# PL=Premier League, BL1=Bundesliga, SA=Serie A, PD=La Liga,
# FL1=Ligue 1, CL=Champions League, EL=Europa League,
# DED=Eredivisie, PPL=Primeira Liga, ELC=Championship
TRACKED_LEAGUE_CODES = [
    "PL",   # Premier League
    "BL1",  # Bundesliga
    "SA",   # Serie A
    "PD",   # Primera Division (La Liga)
    "FL1",  # Ligue 1
    "CL",   # UEFA Champions League
    "ELC",  # Championship
    "DED",  # Eredivisie
    "PPL",  # Primeira Liga
    "BSA",  # Campeonato Brasileiro Série A
    "EC",   # European Championship
    "WC",   # FIFA World Cup
]

# ─── M-Pesa Daraja ───────────────────────────────────────────────────────────
# Get these from: https://developer.safaricom.co.ke
MPESA_ENV             = "sandbox"       # Change to "production" when going live
MPESA_CONSUMER_KEY    = "eYQGdSquo0lTJJWwve7SJAXYxmQtWGv1awuxFiIIRRj7SIlM"
MPESA_CONSUMER_SECRET = "XJzuS0DVWrJz2u1PAMHX4NPT5qbbUOeZikpSoGdekLY9ulmH7aErMeeuoBAQVekD"
MPESA_SHORTCODE       = "174379"        # Sandbox shortcode (replace with yours in production)
MPESA_PASSKEY         = "YOUR_PASSKEY_HERE"
MPESA_CALLBACK_URL    = "https://cuppy-dawn-nonlimitative.ngrok-free.dev"  # Must be public HTTPS URL
                                                                  # Use ngrok for testing locally
#3BL3PG7NwRh5WJlRZbzuD2xRkfB_3DWr1uFBrz7C2ZMyHNQC4

 
# ─── Subscription ─────────────────────────────────────────────────────────────
SUBSCRIPTION_AMOUNT = 50       # KSh 50 per day
SUBSCRIPTION_DAYS   = 1        # How many days one payment unlocks
 
# ─── Database ─────────────────────────────────────────────────────────────────
DB_PATH = "pitchiq.db"         # SQLite file — auto-created on first run

# ─── API Rate Limiting ────────────────────────────────────────────────────────
# football-data.org free tier = 10 requests/minute
# Set to 6 seconds to stay safely under the limit
# Increase to 10+ if you still get 429 errors
API_DELAY_SECONDS = 6
 

# ─── Scheduler ───────────────────────────────────────────────────────────────
SCHEDULE_TIME_UTC = "07:00"   # Daily post time in UTC

# ─── Analysis lines ──────────────────────────────────────────────────────────
GOALS_LINE   = 2.5
CORNERS_LINE = 9.5