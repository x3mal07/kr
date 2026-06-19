import json
import os

FILE_NAME = 'contacts.json'

def load_contacts():
    """Загружает контакты из файла. Если файла нет — возвращает пустой список."""
    # Проверяем, существует ли файл
    if os.path.exists(FILE_NAME):
        # Открываем файл для чтения
        with open(FILE_NAME, 'r', encoding='utf-8') as f:
            # Превращаем JSON-строку обратно в список
            contacts = json.load(f)
            return contacts
    else:
        # Файла нет — возвращаем пустой список
        return []

def save_contacts(contacts):
    """Сохраняет список контактов в файл."""
    # Открываем файл для записи (если файла нет — он создастся)
    with open(FILE_NAME, 'w', encoding='utf-8') as f:
        # Сохраняем список в JSON-формате с отступами для читаемости
        json.dump(contacts, f, ensure_ascii=False, indent=2)

def add_contact():
    """Добавляет новый контакт."""
    print("\n--- Добавление контакта ---")
    
    # Спрашиваем данные у пользователя
    name = input("Введите имя: ")
    phone = input("Введите телефон: ")
    email = input("Введите email: ")
    
    # Загружаем текущие контакты из файла
    contacts = load_contacts()
    
    # Создаём словарь с новым контактом
    new_contact = {
        "name": name,
        "phone": phone,
        "email": email
    }
    
    # Добавляем новый контакт в список
    contacts.append(new_contact)
    
    # Сохраняем обновлённый список в файл
    save_contacts(contacts)
    
    print("✓ Контакт добавлен!")

def show_all():
    """Показывает все контакты."""
    print("\n--- Все контакты ---")
    
    # Загружаем контакты
    contacts = load_contacts()
    
    # Проверяем, есть ли контакты
    if len(contacts) == 0:
        print("Телефонная книга пуста.")
        return
    
    # Проходим по каждому контакту и выводим его
    for contact in contacts:
        name = contact["name"]
        phone = contact["phone"]
        email = contact["email"]
        print(f"Имя: {name} | Телефон: {phone} | Email: {email}")

def search_contact():
    """Ищет контакт по имени."""
    print("\n--- Поиск контакта ---")
    
    # Загружаем контакты
    contacts = load_contacts()
    
    # Проверяем, есть ли контакты
    if len(contacts) == 0:
        print("Телефонная книга пуста.")
        return
    
    # Спрашиваем, кого ищем
    search_name = input("Введите имя для поиска: ")
    
    # Переводим в нижний регистр для удобного поиска
    search_name = search_name.lower()
    
    # Флаг, чтобы понять, нашли ли мы хоть один контакт
    found_any = False
    
    print("\nРезультаты поиска:")
    
    # Проходим по всем контактам
    for contact in contacts:
        contact_name = contact["name"]
        # Переводим имя контакта в нижний регистр и проверяем
        if search_name in contact_name.lower():
            # Нашли совпадение — выводим контакт
            print(f"Имя: {contact['name']} | Телефон: {contact['phone']} | Email: {contact['email']}")
            found_any = True
    
    # Если ничего не нашли
    if found_any == False:
        print("Контакты не найдены.")

def show_menu():
    """Главное меню программы."""
    # Бесконечный цикл, пока пользователь не выберет выход
    while True:
        print("\n" + "=" * 30)
        print("     ТЕЛЕФОННАЯ КНИГА")
        print("=" * 30)
        print("1. Добавить контакт")
        print("2. Показать все контакты")
        print("3. Поиск по имени")
        print("0. Выход")
        print("-" * 30)
        
        # Получаем выбор пользователя
        choice = input("Выберите действие: ")
        
        # Обрабатываем выбор
        if choice == "1":
            add_contact()
        elif choice == "2":
            show_all()
        elif choice == "3":
            search_contact()
        elif choice == "0":
            print("\nДо свидания!")
            break  # Выходим из цикла
        else:
            print("❌ Неверный выбор! Попробуйте снова.")

# Начало программы
if __name__ == '__main__':
    show_menu()