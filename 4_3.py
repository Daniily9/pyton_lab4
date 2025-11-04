def input_float_list() -> list[float]:
    """
    Запитує у користувача дійсні числа з клавіатури
    та повертає їх у вигляді списку.
    """
    float_list = []
    
    # Спочатку питаємо, скільки чисел буде введено
    try:
        n = int(input("Скільки дійсних чисел ви хочете ввести? "))
        if n <= 0:
            print("Кількість має бути додатньою.")
            return []
    except ValueError:
        print("Помилка: потрібно було ввести ціле число.")
        return []

    print(f"\nВведіть {n} дійсних чисел (використовуйте '.' як роздільник, наприклад, 3.14):")
    
    # Введення самих чисел у циклі
    for i in range(n):
        while True: # Цикл для повторення спроби, якщо введення некоректне
            try:
                num_str = input(f"Число {i + 1}: ")
                num_float = float(num_str)
                float_list.append(num_float)
                break # Виходимо з циклу while True, якщо введення успішне
            except ValueError:
                print(f"Помилка: '{num_str}' - це не дійсне число. Спробуйте ще раз.")
                
    return float_list

def convert_and_round_list(float_list: list[float]) -> list[int]:
    """
    Приймає список дійсних чисел і повертає новий список,
    де кожне число округлене до найближчого цілого.
    """
    int_list = []
    for num in float_list:

        rounded_num = round(num)
        int_list.append(rounded_num)
        
    return int_list

def print_list(title: str, items: list):
    """
    Універсальна функція для красивого друку списку.
    """
    print(title)
    if not items: # Якщо список порожній
        print("[]")
        return
        
    # Друк у форматі [item1, item2, item3]
    print("[", end="")
    for i in range(len(items)):
        print(items[i], end="")
        if i < len(items) - 1:
            print(", ", end="")
    print("]")


# --- Головна частина програми ---

if __name__ == "__main__":
    # 1. Отримуємо список від користувача
    original_list = input_float_list()
    
    if original_list: # Якщо список не порожній (тобто введення було успішним)
        # 2. Друкуємо оригінал
        print_list("\nВаш оригінальний список:", original_list)
        
        # 3. Виконуємо перетворення
        converted_list = convert_and_round_list(original_list)
        
        # 4. Друкуємо результат
        print_list("\nСписок після округлення до цілих:", converted_list)
