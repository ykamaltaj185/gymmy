from __future__ import annotations

from datetime import date

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Booking(db.Model):
    __tablename__ = "bookings"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(255), nullable=False, index=True)
    date = db.Column(db.Date, nullable=False)
    service = db.Column(db.String(120), nullable=False)

    def __repr__(self) -> str:  # pragma: no cover
        return f"<Booking id={self.id} email={self.email} date={self.date}>"


class Payment(db.Model):
    __tablename__ = "payments"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=True)
    email = db.Column(db.String(255), nullable=True, index=True)
    amount = db.Column(db.Integer, nullable=False)  # cents
    status = db.Column(db.String(40), nullable=False, default="pending")
    stripe_session_id = db.Column(db.String(255), nullable=True, index=True)
    created_at = db.Column(db.Date, nullable=False, default=date.today)

    def __repr__(self) -> str:  # pragma: no cover
        return f"<Payment id={self.id} amount={self.amount} status={self.status}>"

