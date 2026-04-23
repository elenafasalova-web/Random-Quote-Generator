import sys
import json
import os
import random
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QPushButton, QLabel,
                             QListWidget, QLineEdit, QHBoxLayout, QMessageBox)

# Файл для сохранения истории
DATA_FILE = 'quotes_history.json'

# Начальный список цитат
initial_quotes = [
    {"text": "Be yourself; everyone else is already taken.", "author": "Oscar Wilde", "topic": "Self"},
    {"text": "The only way to do great work is to love what you do.", "author": "Steve Jobs", "topic": "Work"},
    {"text": "Life is what happens when you're busy making other plans.", "author": "John Lennon", "topic": "Life"},
]

def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return []
    return []

def save_data(data):
    try:
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
    except:
        pass

class QuoteGenerator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Random Quote Generator")
        self.quotes = initial_quotes.copy()
        self.history = load_data()

        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        # Кнопка генерации
        self.btn_generate = QPushButton("Сгенерировать цитату")
        self.btn_generate.clicked.connect(self.generate_quote)
        layout.addWidget(self.btn_generate)

        # Поле для отображения текущей цитаты
        self.label_quote = QLabel("")
        self.label_quote.setWordWrap(True)
        layout.addWidget(self.label_quote)

        # История
        self.list_history = QListWidget()
        layout.addWidget(QLabel("История:"))
        layout.addWidget(self.list_history)
        self.update_history()

        # Фильтры
        filter_layout = QHBoxLayout()
        self.filter_author = QLineEdit()
        self.filter_author.setPlaceholderText("Автор")
        self.filter_topic = QLineEdit()
        self.filter_topic.setPlaceholderText("Тема")
        btn_filter = QPushButton("Фильтр")
        btn_filter.clicked.connect(self.apply_filter)

        filter_layout.addWidget(QLabel("Фильтр по автору:"))
        filter_layout.addWidget(self.filter_author)
        filter_layout.addWidget(QLabel("по теме:"))
        filter_layout.addWidget(self.filter_topic)
        filter_layout.addWidget(btn_filter)

        layout.addLayout(filter_layout)

        self.setLayout(layout)

    def generate_quote(self):
        quote = random.choice(self.quotes)
        self.label_quote.setText(f"\"{quote['text']}\"\n— {quote['author']} [{quote['topic']}]")
        self.history.append(quote)
        self.update_history()
        save_data(self.history)

    def update_history(self):
        self.list_history.clear()
        for q in self.history:
            self.list_history.addItem(f"\"{q['text']}\" — {q['author']} [{q['topic']}]")

    def apply_filter(self):
        author_filter = self.filter_author.text().strip().lower()
        topic_filter = self.filter_topic.text().strip().lower()
        filtered = [q for q in self.quotes if
                    (author_filter in q['author'].lower() if author_filter else True) and
                    (topic_filter in q['topic'].lower() if topic_filter else True)]
        if not filtered:
            QMessageBox.information(self, "Нет данных", "Нет цитат по заданным фильтрам.")
            return
        quote = random.choice(filtered)
        self.label_quote.setText(f"\"{quote['text']}\"\n— {quote['author']} [{quote['topic']}]")
        self.history.append(quote)
        self.update_history()
        save_data(self.history)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = QuoteGenerator()
    window.show()
    sys.exit(app.exec_())
