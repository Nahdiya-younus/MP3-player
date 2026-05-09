import sqlite3

conn = sqlite3.connect('music_library.db')
cursor = conn.cursor()

# Create the table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS songs (
        id         INTEGER PRIMARY KEY AUTOINCREMENT,
        title      TEXT NOT NULL,
        image_path TEXT NOT NULL,
        audio_path TEXT NOT NULL
    )
''')

#insert songs
songs = [
    ("On Top of the World",          r"images\image1.jpeg",  r"audio\On Top of the World.mp3"),
    ("Look How High We Can Fly",     r"images\image2.jpeg",  r"audio\Look How High We Can Fly.mp3"),
    ("Two Voices One Song",          r"images\image3.jpeg",  r"audio\Two voices one song.mp3"),
    ("Written in Your Heart",        r"images\image4.jpeg",  r"audio\Written in your Heart.mp3"),
    ("You're the One",               r"images\image5.jpeg",  r"audio\Your the one.mp3"),
    ("What If I Shine",              r"images\image6.webp",  r"audio\What If I Shine.mp3"),
    ("Shooting Star",                r"images\image7.jpg",   r"audio\Shooting Star.mp3"),
    ("Perfect Day",                  r"images\image8.webp",  r"audio\Perfect Day.mp3"),
    ("You Can Tell She's a Princess",r"images\image9.webp",  r"audio\You Can Tell Shes a Princess.mp3"),
    ("Connected",                    r"images\image10.jpg",  r"audio\Connected.mp3"),
    ("Here I Am",                    r"images\image11.webp", r"audio\Here I Am.mp3"),
    ("Mermaid Party",                r"images\image12.jpg",  r"audio\Mermaid Party.mp3"),
    ("Free",                         r"images\image13.webp", r"audio\Free.mp3"),
    ("Derek's Tune",                 r"images\image14.jpg",  r"audio\Dereks Tune.mp3"),
    ("If I Had Magic",               r"images\image15.jpg",  r"audio\If I had magic.mp3"),
    ("I Am a Girl Like You",         r"images\image16.webp", r"audio\I am a Girl Like You.mp3"),
]

cursor.executemany(
    "INSERT INTO songs (title, image_path, audio_path) VALUES (?, ?, ?)",
    songs
)

conn.commit()
conn.close()
print(f"Done! {len(songs)} songs added to music_library.db")