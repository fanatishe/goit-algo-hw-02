"""
Перевірка, чи є рядок паліндромом, за допомогою deque.

Алгоритм роботи:
1. Видаляємо пробіли та переводимо всі символи в нижній регістр.
2. Додаємо всі символи до двосторонньої черги (deque).
3. Порівнюємо символи з початку та кінця черги.
4. Якщо всі пари символів однакові — рядок є паліндромом.

Автор: Анатолій Гапуніч
"""

from collections import deque


def is_palindrome(text: str) -> bool:
    """
    Перевіряє, чи є переданий рядок паліндромом.

    Параметри:
        text (str): Рядок для перевірки.

    Повертає:
        bool: True, якщо рядок є паліндромом, інакше False.

    Виключення:
        TypeError: Якщо вхідні дані не є рядком.
    """
    if not isinstance(text, str):
        raise TypeError("Очікується рядок (str).")

    # Видаляємо пробіли та ігноруємо регістр
    normalized_text = text.replace(" ", "").lower()

    # Створюємо двосторонню чергу
    char_queue = deque(normalized_text)

    # Порівнюємо символи з обох кінців
    while len(char_queue) > 1:
        if char_queue.popleft() != char_queue.pop():
            return False

    return True


def run_tests() -> None:
    """
    Прості перевірки правильності роботи функції.
    """
    test_cases = [
        ("Level", True),
        ("Я несу гусеня", True),
        ("Never odd or even", True),
        ("Madam", True),
        ("Python", False),
        ("Пилип", True),
        ("Do geese see God", True),
        ("abcd", False),
        ("", True),
        ("a", True),
    ]

    print("=== Результати тестування ===")

    for text, expected in test_cases:
        result = is_palindrome(text)
        status = "OK" if result == expected else "error"

        print(f"{status} '{text}' -> {result} (очікувалось: {expected})")


def main() -> None:
    """
    Основна функція програми.
    """
    try:
        user_input = input("Введіть рядок: ")

        if is_palindrome(user_input):
            print("Рядок є паліндромом.")
        else:
            print("Рядок НЕ є паліндромом.")

        # Запит на запуск тестів
        answer = input("\nЗапустити тести? (y/n): ").strip().lower()

        if answer == "y":
            print()
            run_tests()
        elif answer == "n":
            print("Тестування пропущено.")
        else:
            print("Невідома відповідь. Тестування пропущено.")

    except TypeError as error:
        print(f"Помилка: {error}")

    except Exception as error:
        print(f"Непередбачена помилка: {error}")


if __name__ == "__main__":
    main()
