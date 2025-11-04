def input_word_list() -> list[str]:
    """
    Запитує у користувача рядок, розбиває його на слова
    та повертає список слів.
    """
    # Запитуємо одразу ціле речення - це зручніше для користувача
    user_input = input("Введіть речення або слова через пробіл: ")

    words = user_input.split()
    
    return words

def find_shortest_word(words_list: list[str]) -> str | None:
    
    if not words_list:
        return None # Повертаємо None, якщо слів немає

    shortest_word = words_list[0]
    
    for word in words_list[1:]:
        # 4. Порівнюємо довжини
        if len(word) < len(shortest_word):
            # 5. Якщо знайшли слово, яке коротше - оновлюємо
            shortest_word = word
            
    return shortest_word

def print_list(title: str, items: list[str]):
    """
    Універсальна функція для красивого друку списку рядків.
    """
    print(title)
    if not items:
        print("[]")
        return
    
    # Друк у форматі ['слово1', 'слово2']
    print("[", end="")
    for i in range(len(items)):
        print(f"'{items[i]}'", end="") # Додаємо лапки для наочності
        if i < len(items) - 1:
            print(", ", end="")
    print("]")

if __name__ == "__main__":

    my_words = input_word_list()
    
    print_list("\nВаш список слів:", my_words)
    
    shortest = find_shortest_word(my_words)
    
    if shortest is not None:
        print(f"\nНайкоротше слово в списку: '{shortest}'")
        print(f"(Його довжина: {len(shortest)} символи)")
    else:
        # Цей блок спрацює, якщо користувач нічого не ввів
        print("\nВи не ввели жодного слова.")
