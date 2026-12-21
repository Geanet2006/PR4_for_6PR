from random import randint

def read_size():
    while True:
        try:
            rows = int(input("Количество строк (высота): "))
            columns = int(input("Количество столбцов (ширина): "))
            if rows > 0 and columns > 0:
                return rows, columns
        except ValueError:
            pass
        print("Введите целые положительные числа.")

def create_array(rows, columns):
    while True:
        print("2. Автоматически")
        print("0. Назад")
        choice = input("Выбор: ")

        if choice == "0":
            return None

        if choice == "2":
            array = []
            for i in range(rows):
                row = []
                for j in range(columns):
                    number = randint(0, 100)
                    row.append(number)
                array.append(row)
            print("Массив создан.")
            return array

        print("Нет такого пункта.")

def main():
    rows = 0
    columns = 0
    array = []
    print("Практическая работа №4. Вариант 22")

    while True:
        print("\nГлавное меню")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("5. Выход")
        choice = input("Выбор: ")

        if choice == "1":
            rows, columns = read_size()
            array = []
            print(f"Размер массива: {rows} x {columns}")
        elif choice == "2":
            if rows == 0 or columns == 0:
                print("Сначала задайте размер массива.")
            else:
                new_array = create_array(rows, columns)
                if new_array is not None:
                    array = new_array
        elif choice == "5":
            print("Программа завершена.")
            break
        else:
            print("Нет такого пункта.")

if __name__ == "__main__":
    main()
