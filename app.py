from __future__ import annotations

import os
from datetime import datetime

from dotenv import load_dotenv
from flask import Flask, jsonify, redirect, render_template, request, url_for

import stripe

from models import Booking, Payment, db


def create_app() -> Flask:
    load_dotenv()

    app = Flask(__name__)
    app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-change-me")

    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get(
        "DATABASE_URL", "sqlite:///database.db"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    stripe.api_key = os.environ.get("STRIPE_SECRET_KEY", "sk_test_your_key_here")

    with app.app_context():
        db.create_all()

    @app.get("/")
    def home():
        stripe_publishable_key = os.environ.get(
            "STRIPE_PUBLISHABLE_KEY", "pk_test_your_key_here"
        )
        return render_template(
            "home.html",
            stripe_publishable_key=stripe_publishable_key,
            membership_price_usd=50,
        )

    @app.post("/book")
    def book():
        form = request.form
        name = (form.get("name") or "").strip()
        email = (form.get("email") or "").strip()
        date_raw = (form.get("date") or "").strip()
        service = (form.get("service") or "").strip()

        if not (name and email and date_raw and service):
            return redirect(url_for("home", _anchor="book"))

        try:
            parsed_date = datetime.strptime(date_raw, "%Y-%m-%d").date()
        except ValueError:
            return redirect(url_for("home", _anchor="book"))

        booking = Booking(name=name, email=email, date=parsed_date, service=service)
        db.session.add(booking)
        db.session.commit()

        return redirect(url_for("home", _anchor="book", booked="1"))

    @app.post("/create-checkout-session")
    def create_checkout_session():
        payload = request.get_json(silent=True) or {}
        name = (payload.get("name") or "").strip() or None
        email = (payload.get("email") or "").strip() or None

        amount_cents = 5000  # $50 membership

        payment = Payment(name=name, email=email, amount=amount_cents, status="pending")
        db.session.add(payment)
        db.session.commit()

        try:
            base_url = request.host_url.rstrip("/")
            session = stripe.checkout.Session.create(
                mode="payment",
                line_items=[
                    {
                        "price_data": {
                            "currency": "usd",
                            "unit_amount": amount_cents,
                            "product_data": {
                                "name": "Gym Membership — Monthly",
                                "description": "Full access + classes + trainer consult",
                            },
                        },
                        "quantity": 1,
                    }
                ],
                customer_email=email,
                success_url=f"{base_url}{url_for('success')}?session_id={{CHECKOUT_SESSION_ID}}",
                cancel_url=f"{base_url}{url_for('cancel')}",
                metadata={"payment_id": str(payment.id)},
            )

            payment.stripe_session_id = session.id
            db.session.commit()

            return jsonify({"url": session.url})
        except Exception as exc:
            payment.status = "failed"
            db.session.commit()
            return jsonify({"error": "Unable to start checkout.", "detail": str(exc)}), 400

    @app.get("/success")
    def success():
        session_id = request.args.get("session_id")
        if session_id:
            payment = Payment.query.filter_by(stripe_session_id=session_id).first()
            if payment and payment.status != "paid":
                payment.status = "paid"
                db.session.commit()
        return render_template("success.html")

    @app.get("/cancel")
    def cancel():
        return render_template("cancel.html")

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)

