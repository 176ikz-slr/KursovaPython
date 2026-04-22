class Book:

    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.is_available = True

    def get_info(self):
        status = "Налична" if self.is_available else "Заета"
        return f"'{self.title}' от {self.author} ({self.year}) - Стутус: {status}"

    def change_status(self):
        self.is_available = not self.is_available