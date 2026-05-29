BACKGROUND_COLOR = "#B1DDC6"
from tkinter import  *
import pandas as pd
import random
current_card = {}
to_learn = {}

try:
    data = pd.read_csv("./data/words_to_learn.csv")
except FileNotFoundError:
    original_data = pd.read_csv("./data/hindi_words.csv")
    to_learn = original_data.to_dict(orient='records')
else:
    to_learn = data.to_dict(orient="records")
    language_title = list(to_learn[0].keys())

def tick_button():
    to_learn.remove(current_card)
    data = pd.DataFrame(to_learn)
    data.to_csv(f"./data/{language_title[0]} words_to_learn.csv", index = False)

    next_card()



def next_card():
    global current_card, language_title, flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(to_learn)
    language_title = list(to_learn[0].keys())
    canvas.itemconfig(card_background, image = card_front_img)
    canvas.itemconfig(card_title, text=language_title[0], fill = 'black')
    canvas.itemconfig(card_word, text = current_card[language_title[0]], fill = 'black')
    flip_timer = window.after(3000, func=flip_card)

def flip_card():
    global language_title
    language_title = list(to_learn[0].keys())
    canvas.itemconfig(card_title, text = language_title[1], fill = "white")
    canvas.itemconfig(card_word, text = current_card[language_title[1]], fill = "white")
    canvas.itemconfig(card_background, image = card_back_img)

window = Tk()
window.title("Flashy")
window.config(pady= 50, padx= 50, bg = BACKGROUND_COLOR)
flip_timer = window.after(3000, func = flip_card)

canvas = Canvas(width=800, height= 526,bg = BACKGROUND_COLOR,highlightthickness = 0)
card_front_img = PhotoImage(file = "./images/card_front.png")
card_back_img = PhotoImage(file = "./images/card_back.png")
card_background = canvas.create_image(400,263,image = card_front_img)
card_title = canvas.create_text(400,150, text = "", font = ("Arial", 40, "italic"))
card_word = canvas.create_text(400,263,text = "", font = ("Arial",60,'bold'))

canvas.grid(row = 0, column= 0, columnspan=2)

#buttons
check_img = PhotoImage(file = "./images/right.png")
known_button = Button(image = check_img, highlightthickness=0, command= tick_button)
known_button.grid(row = 1, column= 1)

cross_img= PhotoImage(file = "./images/wrong.png")
unknown_button = Button(image = cross_img, highlightthickness=0, command= next_card)
unknown_button.grid(row=1, column=0 )

next_card()






















window.mainloop()