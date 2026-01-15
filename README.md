# 🃏 French Flashcards App

An interactive desktop flashcard application built with **Python** that helps users learn French vocabulary through visual repetition and progress tracking.

The application uses a graphical interface to display flashcards and automatically saves the user’s learning progress.

---

<p align="center">
   <img src="https://github.com/user-attachments/assets/5611232b-bf4f-4266-80c9-59d05c457aea" style="height:300px;">
</p>


## 🎯 Project Purpose

This project was developed to practice and demonstrate:

- Building desktop applications with **Tkinter**
- Managing learning data with **Pandas**
- Reading and writing CSV files
- Event-driven programming with timers
- User interaction and progress persistence

---

## 🧠 How It Works

1. A French word is displayed on a flashcard.
2. After a short delay, the card automatically flips to show the English translation.
3. The user can:
   - ❌ Skip the word if it is not known
   - ✅ Mark the word as learned
4. Learned words are removed from the learning list and saved automatically.
5. Progress is preserved between sessions using a CSV file.

---

## 📁 Project Structure

flashcards-app/   
│   
├── main.py # Application logic and UI   
├── data/   
│ ├── french_words.csv # Original vocabulary dataset   
│ └── words_to_learn.csv # Progress file (auto-generated)   
├── images/   
│ ├── card_front.png   
│ ├── card_back.png   
│ ├── right.png   
│ └── wrong.png   
└── README.md   

---

## 🛠️ Technologies Used

- **Python 3**
- **Tkinter** – graphical user interface
- **Pandas** – data manipulation and persistence
- **CSV** – vocabulary storage
- **random** – card selection logic

---

## ▶️ How to Run the Project

1. Make sure Python 3 is installed.
2. Install the required dependency:
   pip install pandas
3. Run the application:
   python main.py

## Concepts Applied

- Event-driven GUI programming
- Timers and scheduled events (after, after_cancel)
- File handling and persistence
- Data filtering and transformation
- State management within an application
- User feedback and interaction flow

## Possible Future Improvements

- Add support for multiple languages
- Allow custom vocabulary imports
- Add difficulty levels or spaced repetition
- Improve UI responsiveness
- Add statistics and learning insights
- Refactor code into modules
