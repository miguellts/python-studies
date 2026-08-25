from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
#criar database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///teste.db'#sempre termina com .db

db = SQLAlchemy(app)
class Destination(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    destination_= db.Column(db.String(100), nullable=False)
    country = db.Column(db.String(50), nullable=False)
    rating = db.Column(db.Float, nullable=False)


    def to_dict(self):
        return {
            'id': self.id,
            'destination': self.destination,
            'country': self.country,
            'rating': self.rating
        }

with app.app_context():
    db.create_all()  # Cria as tabelas no banco de dados
#criar routes
@app.route('/')
def home():
    return jsonify({'message': 'Welcome to the TEST API!'})













if __name__ == '__main__':
    app.run(debug=True)