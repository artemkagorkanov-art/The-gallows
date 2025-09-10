import random
import tkinter as tk
from tkinter import ttk
from pygame import mixer

# Инициализация Pygame и загрузка музыки
mixer.init()
mixer.music.load('Keys_of_Moon_-_Warm_Memories_-_Emotional_Inspiring_Piano_67431013.mp3')
mixer.music.play(-1)


class HangmanGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Игра Виселица")
        self.root.geometry("800x600")
        self.root.configure(bg='#34495e')

        # Настройка стиля
        self.style = ttk.Style()
        self.style.configure("TButton",
                             background="#2ecc71",
                             foreground="black",
                             padding=10,
                             font=("Helvetica", 14))
        self.style.map("TButton", background=[('active', '#27ae60')])

        # Создаем Canvas для виселицы
        self.canvas = tk.Canvas(self.root, width=400, height=300, bg='#2c3e50')
        self.canvas.pack(pady=(20, 10))  # Увеличиваем отступ сверху для лучшего выравнивания

        self.word_to_guess = ""
        self.board = []
        self.rletters = []
        self.stages = ["",
                       "________      ",
                       "|      |      ",
                       "|      O      ",
                       "|     /|\\    ",
                       "|     / \\    ",
                       "|             "
                       ]
        self.wrong = 0
        self.win = False
        self.hints_used = 0

        # Список слов
        self.words = {
            'легкий': ["кот", "дом", "мак", "кит", "сок"],
            'средний': ["машина", "трактор", "птица", "окно", "вода"],
            'сложный': ["вертолет", "программист", "компьютер", "операция", "планета"]
        }

        self.create_widgets()

    def create_widgets(self):
        # Заголовок игры
        self.title_label = tk.Label(self.root, text="Добро пожаловать в игру Виселица!", fg='white', bg='#34495e',
                                    font=("Helvetica", 26, "bold"))
        self.title_label.pack(pady=(20, 10))

        # Уровень сложности
        self.label_difficulty = tk.Label(self.root, text="Выбери уровень сложности:", fg='white', bg='#34495e',
                                         font=("Helvetica", 20))
        self.label_difficulty.pack(pady=5)

        self.difficulty = tk.StringVar()
        self.difficulty.set("легкий")

        self.difficulty_menu = ttk.Combobox(self.root, textvariable=self.difficulty,
                                            values=["легкий", "средний", "сложный"], font=("Helvetica", 16))
        self.difficulty_menu.pack(pady=10)

        # Поле для слова
        self.word_label = tk.Label(self.root, text="", fg='white', bg='#34495e', font=("Helvetica", 18))
        self.word_label.pack(pady=20)

        # Поле для ввода буквы
        self.entry = tk.Entry(self.root, font=("Helvetica", 16), justify='center')
        self.entry.pack(pady=10)

        # Кнопки управления
        self.submit_button = ttk.Button(self.root, text="Ввести", command=self.check_letter, width=20)
        self.submit_button.pack(pady=5)

        self.save_difficulty_button = ttk.Button(self.root, text="Сохранить уровень сложности",
                                                 command=self.save_difficulty_and_start_game, width=50)
        self.save_difficulty_button.pack(pady=5)

        self.new_game_button = ttk.Button(self.root, text="Новое слово", command=self.new_game, width=30)
        self.new_game_button.pack(pady=5)

        self.hint_button = ttk.Button(self.root, text="Подсказка", command=self.give_hint, width=30)
        self.hint_button.pack(pady=5)

        self.exit_button = ttk.Button(self.root, text="Выход", command=self.root.destroy, width=30)
        self.exit_button.pack(pady=5)

        # Загружаем звуковые файлы
        self.correct_sound = mixer.Sound("archivo.mp3")
        self.incorrect_sound = mixer.Sound("archivo1.mp3")
        self.win_sound = mixer.Sound("archivo2.mp3")
        self.lose_sound = mixer.Sound("archivo3.mp3")

    def start_game(self):
        difficulty_level = self.difficulty.get()
        self.word_to_guess = random.choice(self.words[difficulty_level])
        self.rletters = list(self.word_to_guess)
        self.board = ["__"] * len(self.word_to_guess)
        self.wrong = 0
        self.win = False
        self.hints_used = 0

        self.update_display()

    def update_display(self):
        self.canvas.delete("all")
        start_x = 150  # Начальная позиция по горизонтали
        start_y = 20  # Начальная позиция по вертикали
        line_spacing = 30  # Расстояние между строками

        for i, stage in enumerate(self.stages[0:self.wrong + 1]):
            self.canvas.create_text(start_x, start_y + i * line_spacing, text=stage, fill='white',
                                    font=("Helvetica", 16), anchor='nw')

        self.word_label.config(text=' '.join(self.board))

    def check_letter(self):
        char = self.entry.get().lower()
        self.entry.delete(0, tk.END)

        if not char.isalpha() or len(char) != 1:
            self.title_label.config(text="Пожалуйста, введите только одну букву.", fg='red')
            return

        if char in self.rletters:
            for index in range(len(self.rletters)):
                if self.rletters[index] == char:
                    self.board[index] = char
            self.rletters = [' ' if letter == char else letter for letter in self.rletters]
            self.correct_sound.play()
        else:
            self.wrong += 1
            self.title_label.config(text="Буквы '{}' нет в слове.".format(char), fg='red')
            self.incorrect_sound.play()

        if "__" not in self.board:
            self.win = True

        self.update_display()

        if self.win:
            self.title_label.config(text="Поздравляю! Ты угадал слово: {}".format(self.word_to_guess), fg='green')
            self.win_sound.play()
        elif self.wrong == len(self.stages) - 1:
            self.title_label.config(text="Ты проиграл! Загаданное слово было: {}".format(self.word_to_guess), fg='red')
            self.lose_sound.play()

    def save_difficulty_and_start_game(self):
        self.start_game()
        self.title_label.config(
            text="Уровень сложности: {}. Как ты думаешь, что это может быть за слово?".format(self.difficulty.get()))

    def new_game(self):
        self.start_game()
        self.title_label.config(text="Добро пожаловать в игру Виселица!")

    def give_hint(self):
        if self.hints_used < 2:
            available_letters = [letter for letter, board_letter in zip(self.rletters, self.board) if
                                 board_letter == "__"]
            if available_letters:
                hint_letter = random.choice(available_letters)
                for index in range(len(self.rletters)):
                    if self.rletters[index] == hint_letter:
                        self.board[index] = hint_letter
                self.update_display()
                self.hints_used += 1
                self.title_label.config(
                    text=f"Подсказка! Одна из букв - {hint_letter}. Осталось подсказок: {2 - self.hints_used}")
            else:
                self.title_label.config(text="Нет доступных букв для подсказки.")
        else:
            self.title_label.config(text="Извини, все подсказки использованы.")


def main():
    root = tk.Tk()
    game = HangmanGame(root)
    game.start_game()
    root.mainloop()


if __name__ == "__main__":
    main()
