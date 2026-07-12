"""
Система обробки заявок.

Програма:
1. generate_request створює нові заявки.
2. process_request додає їх до черги.
3. main імітує роботу черги:
   - генерує рандомні заявки (деякі з них обробляє)
   потім послідовно обробляє заявки, що залишилися.
4. Після завершення перевіряє, що черга порожня.

Автор: Анатолій Гапуніч
"""

from queue import Queue, Empty
from itertools import count
import random
import time


# Лічильник для створення унікальних номерів заявок
request_counter = count(1)

# Черга заявок
request_queue = Queue()


def generate_request(queue: Queue) -> None:
    """
    Створює нову заявку та додає її до черги.

    Args:
        queue: Черга заявок.
    """
    try:
        request = {
            "id": next(request_counter),
            "client": f"Client_{random.randint(100, 999)}",
        }

        queue.put(request)

        print(
            f"Створено заявку №{request['id']} "
            f"від {request['client']}. "
            f"У черзі: {queue.qsize()}"
        )

    except Exception as error:
        print(f"Помилка під час створення заявки: {error}")


def process_request(queue: Queue) -> None:
    """
    Обробляє одну заявку з черги.

    Args:
        queue: Черга заявок.
    """
    try:
        request = queue.get_nowait()

        print(f"Обробляється заявка №{request['id']} від {request['client']}")

        # Імітація часу обробки
        time.sleep(0.5)

        queue.task_done()

        print(f"Заявку №{request['id']} успішно оброблено.")

    except Empty:
        print("Черга порожня. Немає заявок для обробки.")

    except Exception as error:
        print(f"Помилка під час обробки заявки: {error}")


def main() -> None:
    """
    Головна функція програми.
    """
    print("=== Система обробки заявок ===\n")

    try:
        for _ in range(10):
            # Випадково створюємо від 0 до 2 заявок
            for _ in range(random.randint(0, 2)):
                generate_request(request_queue)

            # Обробляємо одну заявку
            process_request(request_queue)

            print("-" * 40)
            time.sleep(0.5)

        print("\nЗавершуємо обробку залишку черги...")

        while not request_queue.empty():
            process_request(request_queue)

        # Перевірка результату
        if request_queue.empty():
            print("\nПеревірка успішна: всі заявки оброблені.")
        else:
            print("\nПеревірка не пройдена: у черзі залишились заявки.")

    except KeyboardInterrupt:
        print("\nПрограму перервано користувачем.")

    except Exception as error:
        print(f"Несподівана помилка: {error}")


if __name__ == "__main__":
    main()
