from abc import ABC, abstractmethod
class Person(ABC):
    def __init__(self, name):
        self.__name=name
    def get_name(self):
        return self.__name
    @abstractmethod
    def get_info(self):
        pass
    @abstractmethod
    def menus(self):
        pass


class Book:
    def __init__(self, name, author, statys="Доступна"):
        self.__name = name
        self.__author=author
        self.__statys = statys        
    def get_name(self):
        return self.__name
    def get_author(self):
        return self.__author
    def get_statys(self):
        return self.__statys
    def set_statys (self, statys):
        self.__statys = statys
    def get_info(self):
        return f"{self.__name} | {self.__author} | {self.__statys}"
        

class Bibliotekar(Person):
    def __init__(self, name):
        super().__init__(name)

    def get_info(self):
        return f"Библиотекарь: {self.get_name()}"
    def menus(self):
        print("Меню библиотекаря")
        print("1. Добавить новую книгу")
        print("2. Удалить книгу из системы")
        print("3. Зарегистрировать нового пользователя")
        print("4. Просмотреть список всех пользователей")
        print("5. Просмотреть список всех книг")
        print("0. Назад")


class User(Person):
    def __init__(self, name):
        super().__init__(name)
        self.__taken_books = []  

    def get_info(self):
        return f"Пользователь: {self.get_name()}"
    def menus(self):
        print("Меню пользователя")
        print("1. Просмотреть доступные книги")
        print("2. Взять книгу")
        print("3. Вернуть книгу")
        print("4. Просмотреть список всех взятых книг им")
        print("0. Назад")
    def take_book(self, book_name):
        self.__taken_books.append(book_name)
    def return_book(self,book_name):
        if book_name in self.__taken_books:
            self.__taken_books.remove(book_name)
            return True
        else:
            return False
    def get_taken_books(self):
        return self.__taken_books
    def set_taken_books(self, book):
        self.__taken_books=book


class Library:
    def __init__(self):
        self.__books=[]
        self.__users=[]
        self.import_data()

    def import_data(self):
        try:
            with open("books.txt", "r", encoding="utf-8") as file:
                for line in file:
                    line=line.strip()
                    if len(line) > 0:
                        new_line=line.split("|")
                        name=new_line[0].strip()
                        author=new_line[1].strip()
                        statys=new_line[2].strip()
                        self.__books.append(Book(name, author, statys))
            print("Книги успешно загружены")
        except FileNotFoundError:
            print("Файл books.txt не найден. ИМеется пустой список")

        try:
            with open("users.txt", "r", encoding="utf-8") as file:
                for line in file:
                    line=line.strip()
                    if len(line)>0:
                        new_line=line.split("|")
                        name=new_line[0].strip()
                        user=User(name)
                        if len(new_line)>1:
                            books_string=new_line[1].strip()
                            if len(books_string)>0:
                                books_list=books_string.split(",")
                                clean_books=[]
                                for book in books_list:
                                    clean_book=book.strip()
                                    if len(clean_book):
                                        clean_books.append(clean_book)
                                user.set_taken_books(clean_books) 
                        self.__users.append(user)                                                                                               
            print("Пользователи успешно загружены")
        except FileNotFoundError:
            print("Файл users.txt не найден. ИМеется пустой список")
           

    def save_data(self):
        with open("books.txt", "w", encoding="utf-8") as file:
            for book in self.__books:
                file.write(book.get_info()+ "\n")
            
        with open("users.txt", "w", encoding="utf-8") as file:
            for user in self.__users:
                book_str=",".join(user.get_taken_books())
                file.write(f"{user.get_name()} | {book_str}\n")

    #функции библиотекаря
    def add_book(self):
        name = input("Введите книгу:")
        author = input("Введите автора: ")
        self.__books.append(Book(name, author))
        print(f"Добавлена книга: {name}")

    def all_books(self):
        if len(self.__books)<1:
            print("Книг нет")
            return
        print("Все книги: ")
        num=1
        for book in self.__books:
            print(f"{num}. {book.get_info()}")
            num+=1

    def del_book(self):
        self.all_books()
        name = input("Введите книгу:")
        for book in self.__books:
            if name == book.get_name():
                self.__books.remove(book)
                print(f"Книга {name} удалена")
                return
        print("Книга не найдена")

    def registr_user(self):
        name = input("Введите иимя нового пользователя:")
        for user in self.__users:
            if user.get_name()==name:
                print(f"Пользователь {name} уже зарегистрирован")
                return
        self.__users.append(User(name))
        print(f"Пользователь {name} зарегистрирован")

    def all_users(self):
        if len(self.__users)<1:
            print("Пользователей нет")
            return
        print("Все пользователи: ")
        num=1
        for user in self.__users:
            books=user.get_taken_books()
            if len(books)>0:
                print(f"{num}. {user.get_name()} | Книги: {', '.join(books)}")
            else:
                print(f"{num}. {user.get_name()} | Книг нет")
            num+=1
    #методы пользователя
    def available_books(self):
        print("Доступные книги: ")
        found = False
        num = 1
        for book in self.__books:
            if book.get_statys()=="Доступна":
                print(f"{num}. {book.get_name()} - {book.get_author()}")
                found = True
            num +=1
        if not found:
            print("Нет доступных книг")

    def find_user(self, user_name):
        for user in self.__users:
            if user.get_name() == user_name: 
                return user
        return None
    
    def take_book(self, user_name):
        user = self.find_user(user_name)
        if user is None:
            print("Пользователь не найден")
            return
        self.available_books()
        book_name = input("Введите название книги: ")
        for book in self.__books:
            if book.get_name() == book_name:
                if book.get_statys() == "Выдана":
                    print("Эта книга уже выдана")
                    return
                else:
                    book.set_statys("Выдана")
                    user.take_book(book_name)
                    print(f"Вы взяли книгу: {book_name}")
                    self.save_data()
                    return
        print("Книга не найдена")
    
    def return_book(self, user_name):
        user = self.find_user(user_name)
        if user is None:
            print("Пользователь не найден")
            return
        self.user_books(user_name) 
        book_name = input("Введите название книги: ")
        if user.return_book(book_name):
            for book in self.__books:
                if book.get_name() == book_name:
                    book.set_statys("Доступна")
                    break
            print(f"Книга {book_name} возвращена")
            self.save_data()
        else:
            print("У вас такой книги нет")

    def user_books(self, user_name):
        user = self.find_user(user_name)
        if user is None:
            print("Пользователь не найден")
            return
        books = user.get_taken_books()
        if len(books)==0:
            print("У вас нет взятых книг")
        else:
            print("Ваши книги: ")
            num = 1
            for book in books:
                print(f"{num}. {book}")
                num+=1


class Menu(): 
    library = Library()  
    while True:
        print("Выберите роль: ")
        print("1. Библиотекарь")
        print("2. Пользователь")
        print("3. Выход из программы")
        choise = int(input("Ваш выбор: "))
        if choise==1:
            bibliotekar = Bibliotekar("Библиотекарь")
            print(bibliotekar.get_info())
            while True:
                bibliotekar.menus()
                action=int(input("Ваш выбор: "))
                if action==1:
                    library.add_book()
                    print("-----------------------------------------------")
                    library.save_data()
                elif action==2:
                    library.del_book()
                    print("-----------------------------------------------")
                    library.save_data()
                elif action==3:
                    library.registr_user()
                    print("-----------------------------------------------")
                    library.save_data()
                elif action==4:
                    library.all_users()
                    print("-----------------------------------------------")
                elif action==5:
                    library.all_books()
                    print("-----------------------------------------------")
                elif action==0:
                    break
                else:
                    print("Некорректный выход")
                    print("-----------------------------------------------")

        elif choise==2:
            user_name = input("Введите ваше имя: ")
            if library.find_user(user_name) is None:
                print("Пользователь не зарегистрирован, обратитесь к библиотекарю")
                continue
            else:
                user = User(user_name)
                print(user.get_info())
                while True:
                    user.menus()
                    action=int(input("Ваш выбор: "))
                    if action == 1:
                        library.available_books()
                        print("-----------------------------------------------")
                    elif action == 2:
                        library.take_book(user_name)
                        print("-----------------------------------------------")
                    elif action == 3:
                        library.return_book(user_name)
                        print("-----------------------------------------------")
                    elif action == 4:
                        library.user_books(user_name)
                        print("-----------------------------------------------")
                    elif action == 0:
                        break
                    else:
                        print("Некорректный выход")
                        print("-----------------------------------------------")

        elif choise==3:
            library.save_data()
            print("Выход из программы")
            break
        else:
            print("Ввод некорректен")
