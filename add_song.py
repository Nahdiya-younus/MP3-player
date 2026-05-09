import sqlite3

def add_song(title, image_path, audio_path):
    conn = sqlite3.connect('music_library.db')
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO songs (title, image_path, audio_path) VALUES (?, ?, ?)",
        (title, image_path, audio_path)
    )
    conn.commit()
    conn.close()
    print(f"Added: {title}")

# ── Edit these and run the file ──
add_song(
    title      = "Find Yourself in the Song",
    image_path = r"images\image17.jpg",
    audio_path = r"audio\Find Yourself in the Song.mp3"
)