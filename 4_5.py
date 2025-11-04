import random

def generate_random_set(size: int, min_val: int, max_val: int) -> set:
    """
    Генерує множину (set) випадкових цілих чисел.
    
    :param size: Скільки елементів спробувати згенерувати.
    :param min_val: Мінімальне можливе значення.
    :param max_val: Максимальне можливе значення.
    :return: Множина випадкових чисел.
    """
    generated_set = set()
    # Цикл for, щоб додати 'size' випадкових елементів
    for _ in range(size):
        random_number = random.randint(min_val, max_val)
        generated_set.add(random_number)
    return generated_set

def find_intersection(set_a: set, set_b: set) -> set:
    """
    Головна функція, яка виконує операцію за варіантом.
    Знаходить елементи, які входять в обидві множини (перетин).
    """
    # .intersection() - це стандартний метод множин для цієї задачі
    # Альтернативний, коротший синтаксис: return set_a & set_b
    return set_a.intersection(set_b)

def print_set(title: str, a_set: set):
    """
    Функція для друку множини на екран з назвою.
    """
    print(title)
    if not a_set:
        # Окремо обробляємо випадок порожньої множини
        print("{} (Множина порожня)")
    else:
        # set() автоматично виведеться у фігурних дужках {1, 5, 10}
        print(a_set)


# --- Головна частина програми ---

if __name__ == "__main__":
    
    # 1. Генерація двох множин
    # (Ми робимо діапазони, що перетинаються, щоб результат був цікавішим)
    set_1 = generate_random_set(size=15, min_val=1, max_val=20)
    set_2 = generate_random_set(size=15, min_val=10, max_val=30)
    
    # 2. Друк початкових множин
    print_set("Множина 1 (згенерована):", set_1)
    print_set("Множина 2 (згенерована):", set_2)
    
    print("-" * 30) # Роздільник
    
    # 3. Виконання операції (завдання за варіантом)
    common_elements = find_intersection(set_1, set_2)
    
    # 4. Друк результату
    print_set("Результат (елементи, що входять в обидві множини):", common_elements)
