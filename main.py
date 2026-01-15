from tkinter import *
import pandas
import random

try:
    data = pandas.read_csv('./data/words_to_learn.csv')
except FileNotFoundError:
    data = pandas.read_csv('./data/french_words.csv')
to_learn = data.to_dict(orient="records")


def show_answer():
    card.itemconfig(card_language, text='English', fill='white')
    card.itemconfig(card_word, text=current_card['English'], fill='white')
    card.itemconfig(card_face, image=card_back_img)


def right():
    to_learn.remove(current_card)
    data = pandas.DataFrame(to_learn)
    data.to_csv('./data/words_to_learn.csv', index=False)
    change_card()


def change_card():
    global current_card, flip_timer
    window.after_cancel(flip_timer)
    card.itemconfig(card_face, image=card_front_img)
    current_card = random.choice(to_learn)
    card.itemconfig(card_language, text='French', fill='black')
    card.itemconfig(card_word, text=current_card['French'], fill='black')
    flip_timer = window.after(3000, show_answer)


BACKGROUND_COLOR = "#B1DDC6"

window = Tk()
window.title('Flashy')
window.config(bg=BACKGROUND_COLOR, padx=50, pady=50)
flip_timer = window.after(3000, show_answer)

card = Canvas(width=800, height=526, bg=BACKGROUND_COLOR, highlightthickness=0)
card_front_img = PhotoImage(file='./images/card_front.png')
card_back_img = PhotoImage(file='./images/card_back.png')
card_face = card.create_image(400, 263, image=card_front_img)
card.grid(row=0, column=0, columnspan=2)
card_language = card.create_text(400, 150, text="french", font=('Ariel', 40, 'italic'))
card_word = card.create_text(400, 263, text='', font=('Ariel', 60, 'bold'))


cross_image = PhotoImage(file='./images/wrong.png')
cross_button = Button(image=cross_image, highlightthickness=0, borderwidth=0, command=change_card)
cross_button.grid(row=1, column=0)

check_image = PhotoImage(file='./images/right.png')
check_button = Button(image=check_image, highlightthickness=0, borderwidth=0, command=right)
check_button.grid(row=1, column=1)

change_card()





window.mainloop()

