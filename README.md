# IRONPULSE (Flask Gym Website)

Premium gym landing page with:
- Booking system stored in SQLite via SQLAlchemy
- Stripe Checkout (test keys placeholders)
- Modern UI (AOS scroll animations, video modal, responsive navbar)

## Setup

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python app.py
```

Open `http://127.0.0.1:5000`.

## Stripe

- Set `STRIPE_SECRET_KEY` and `STRIPE_PUBLISHABLE_KEY` in `.env` (use Stripe test keys).
- The membership checkout uses `$50` via `price_data` (no pre-created Price needed).

## Database

- SQLite file: `database.db`
- Tables: `bookings`, `payments`

