import sqlite3

def init_db():
    connection = sqlite3.connect('movies.db')
    connection.execute('PRAGMA foreign_keys = ON')
    connection.execute('''
        CREATE TABLE IF NOT EXISTS friends (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE
        )
    ''')

    connection.execute('''
        CREATE TABLE IF NOT EXISTS friend_genres(
            friend_id INTEGER NOT NULL REFERENCES friends(id),
            genre TEXT NOT NULL,
            PRIMARY KEY (friend_id, genre)
        )
    ''')
    connection.commit()
    connection.close()

def save_friend(name, wishes):
    connection = sqlite3.connect('movies.db')
    connection.execute('PRAGMA foreign_keys = ON')
    cursor = connection.execute(
        'INSERT INTO friends (name) VALUES (?)',
        (name,)
    )
    friend_id = cursor.lastrowid
    for genre in wishes:
        connection.execute(
            'INSERT INTO friend_genres (friend_id, genre) VALUES (?, ?)',
            (friend_id, genre)
        )
    connection.commit()
    connection.close()

def load_friends():
    connection = sqlite3.connect('movies.db')
    connection.execute('PRAGMA foreign_keys = ON')
    rows = connection.execute('''
        SELECT friends.name, friend_genres.genre
        FROM friends
        JOIN friend_genres ON friends.id = friend_genres.friend_id
        ORDER BY friends.id, friend_genres.genre
    ''').fetchall()
    connection.close()
    friends = {}
    for name, genre in rows:
        if name not in friends:
            friends[name] = []
        friends[name].append(genre)
    return friends

def delete_friend(name):
    connection = sqlite3.connect('movies.db')
    connection.execute('PRAGMA foreign_keys = ON')
    connection.execute('''
        DELETE FROM friend_genres
        WHERE friend_id = (SELECT id FROM friends WHERE name = ?)
    ''', (name,))
    connection.execute('DELETE FROM friends WHERE name = ?', (name,))
    connection.commit()
    connection.close()
