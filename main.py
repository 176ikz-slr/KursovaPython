from models import Book

library = []

library.append(Book("Под игото", "Иван Вазов", 1894))
library.append(Book("Тютюн", "Димитър Димов", 1951))
library.append(Book("Времеразделно", "Антон Дончев", 1964))

def main_menu():
    while True:
        print("--- БИБЛИОТЕЧНА СИСТЕМА ---")
        print("1. Покажи всички книги")
        print("2. Търси книга по година")
        print("3. Заеми/Върни книга (промяна на статус)")
        print("4. Сортирай книгите по година")
        print("0. Изход")

        choice = input("Избери опция: ")

        if choice == "1":
            print("Списък с книги:")
            for book in library:
                print(book.get_info())

        elif choice == "2":
            search_year = int(input("Въведи година за търсене: "))
            found = False
            for book in library:
                if book.year == search_year:
                    print(f"Намерена: {book.get_info()}")
                    found = True
            if not found:
                print("Няма открити книги от тази година.")

        elif choice == "3":
            title = input("Въведи заглавие на книгата: ")
            for book in library:
                if title.lower() in book.title.lower():
                    book.change_status()
                    print(f"Статусът на '{book.title}' е променен.")

        elif choice == "4":
            library.sort(key=lambda x: x.year)
            print("Книгите бяха сортирани успешно!")

        elif choice == "0":
            print("Довиждане!")
            break
        else:
            print("Невалиден избор, опитай пак.")

if __name__ == "__main__":
    main_menu()