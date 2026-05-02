from flask import Flask
from flask_sqlalchemy import SQLAlchemy 


app = Flask(__name__)


app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'


db = SQLAlchemy(app)

class Artist(db.Model):
    __tablename__ = 'artists'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50))

    albums = db.relationship('Album', backref='artist', cascade="all, delete")


class Album(db.Model):
    __tablename__ = 'albums'
    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(50))
    artist_id = db.Column(db.Integer, db.ForeignKey('artists.id', ondelete='CASCADE'))

    songs = db.relationship('Song', backref='album', cascade="all, delete")


class Song(db.Model):
    __tablename__ = 'songs'
    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(50))
    album_id = db.Column(db.Integer, db.ForeignKey('albums.id', ondelete='CASCADE'))


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)


menga shunaqa 100 foiz toliq qilib 5 ta masala yozib ber
