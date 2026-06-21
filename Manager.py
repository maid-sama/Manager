import os
import sys

def list_files():
    """Выводит список файлов и папок в текущей директории."""
    try:
        items = os.listdir('.')
        if not items:
            print("Директория пуста.")
        else:
            print("\nСодержимое текущей директории:")
            for item in items:
                # Определяем тип (папка/файл) для наглядности
                if os.path.isdir(item):
                    print(f"  [ПАПКА] {item}")
                else:
                    print(f"  [ФАЙЛ]  {item}")
    except PermissionError:
        print("Ошибка: недостаточно прав для чтения директории.")
    except OSError as e:
        print(f"Ошибка при доступе к директории: {e}")

def create_file():
    """Создаёт пустой файл с указанным именем."""
    name = input("Введите имя файла (с расширением): ").strip()
    if not name:
        print("Имя файла не может быть пустым.")
        return
    try:
        # Используем режим 'x' для безопасного создания (не перезаписывает существующий)
        with open(name, 'x'):
            pass
        print(f"Файл '{name}' успешно создан.")
    except FileExistsError:
        print(f"Ошибка: файл '{name}' уже существует.")
    except PermissionError:
        print(f"Ошибка: недостаточно прав для создания файла '{name}'.")
    except OSError as e:
        print(f"Ошибка при создании файла: {e}")

def create_directory():
    """Создаёт папку с указанным именем."""
    name = input("Введите имя папки: ").strip()
    if not name:
        print("Имя папки не может быть пустым.")
        return
    try:
        os.mkdir(name)
        print(f"Папка '{name}' успешно создана.")
    except FileExistsError:
        print(f"Ошибка: папка '{name}' уже существует.")
    except PermissionError:
        print(f"Ошибка: недостаточно прав для создания папки '{name}'.")
    except OSError as e:
        print(f"Ошибка при создании папки: {e}")

def delete_file():
    """Удаляет указанный файл."""
    name = input("Введите имя файла для удаления: ").strip()
    if not name:
        print("Имя файла не может быть пустым.")
        return
    try:
        os.remove(name)
        print(f"Файл '{name}' успешно удалён.")
    except FileNotFoundError:
        print(f"Ошибка: файл '{name}' не найден.")
    except PermissionError:
        print(f"Ошибка: недостаточно прав для удаления файла '{name}'.")
    except OSError as e:
        print(f"Ошибка при удалении файла: {e}")

def main():
    """Главное меню программы."""
    while True:
        print("\n" + "="*40)
        print("ПРОСТЕЙШИЙ ФАЙЛОВЫЙ МЕНЕДЖЕР")
        print("="*40)
        print("1. Просмотр всех файлов и папок")
        print("2. Создать файл")
        print("3. Создать папку")
        print("4. Удалить файл")
        print("5. Выход")
        print("-"*40)

        choice = input("Выберите пункт меню (1-5): ").strip()

        if choice == '1':
            list_files()
        elif choice == '2':
            create_file()
        elif choice == '3':
            create_directory()
        elif choice == '4':
            delete_file()
        elif choice == '5':
            print("До свидания!")
            sys.exit(0)
        else:
            print("Неверный ввод. Пожалуйста, выберите число от 1 до 5.")

if __name__ == "__main__":
    main()