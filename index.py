import customtkinter as ctk
from PIL import ImageTk, Image
import pygame
import sqlite3


def load_songs_from_db():
    #return as a list
    conn   = sqlite3.connect('music_library.db')
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, image_path, audio_path FROM songs ORDER BY id")
    songs  = cursor.fetchall()
    conn.close()
    return songs


def load_tk_image(path, size=(300, 165)):
    # open image 
    img = Image.open(path).resize(size, Image.Resampling.LANCZOS)
    return ImageTk.PhotoImage(img)

#initialize window
root = ctk.CTk()
root.title("MP3 Player")
root.minsize(300, 300)
root.maxsize(350, 350)
root.geometry("300x350+50+50")

#load bg image
#display bg image
bg_image = ctk.CTkImage(
    light_image=Image.open("background1.jpg"),
    dark_image=Image.open("background1.jpg"),
    size=(600, 400)
)
bg_label = ctk.CTkLabel(root, image=bg_image, text="", bg_color='#DE5D83')
bg_label.image = bg_image
bg_label.place(relwidth=1, relheight=1)

#load songs-list, titles, imagepaths and audiopaths
songs     = load_songs_from_db()
titles    = [s[1] for s in songs]   
img_paths = [s[2] for s in songs]   
aud_paths = [s[3] for s in songs]  

pygame.mixer.init()

firstplay = True
playing = False
i = 0

border_frame = ctk.CTkFrame(root, border_width=1, border_color="black", fg_color="transparent")
border_frame.pack(padx=30, pady=30)

tk_image    = load_tk_image(img_paths[i])
image_label = ctk.CTkLabel(border_frame, image=tk_image, text="")
image_label.image = tk_image
image_label.pack(padx=10, pady=10)


def load_song(index):
    global tk_image, playing, firstplay, i
    i = index

    tk_image = load_tk_image(img_paths[i])
    image_label.configure(image=tk_image)
    image_label.image = tk_image

    label1.configure(text=titles[i])

    #play audio
    pygame.mixer.music.load(aud_paths[i])
    pygame.mixer.music.play(loops=0)
    playing   = True
    firstplay = False



def play_button():
    global playing, firstplay
    if firstplay:
        load_song(i)               
    elif playing:
        pygame.mixer.music.pause()
        playing = False
    else:
        pygame.mixer.music.unpause()
        playing = True

def next_button():
    load_song((i + 1) % len(songs))

def back_button():
    load_song((i - 1) % len(songs))


def load_btn_img(path):
    img = Image.open(path).resize((60, 60), Image.Resampling.LANCZOS)
    return ImageTk.PhotoImage(img)

playimg = load_btn_img('play.png')
backimg = load_btn_img('back.png')
nextimg = load_btn_img('next.png')


label1 = ctk.CTkLabel(
    root, text="─── ⋆⋅☆⋅⋆ ──",
    font=ctk.CTkFont("Arial", 18),
    text_color="black", fg_color="#DE5D83", width=240
)
label1.pack()


BTN_CFG = dict(
    text="", width=50, height=50, corner_radius=1,
    fg_color="#DE5D83", hover_color=("#e0e0e0", "#333333"), border_width=0
)

btn_frame = ctk.CTkFrame(root, fg_color="transparent",
                         bg_color="#DE5D83", corner_radius=0, border_width=0)
btn_frame.pack(pady=10)

ctk.CTkButton(btn_frame, command=back_button, image=backimg, **BTN_CFG).pack(side='left', padx=10)
ctk.CTkButton(btn_frame, command=play_button, image=playimg, **BTN_CFG).pack(side='left', padx=15)
ctk.CTkButton(btn_frame, command=next_button, image=nextimg, **BTN_CFG).pack(side='left', padx=10)

root.mainloop()