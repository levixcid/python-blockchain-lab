import hashlib
import datetime

class Block:
    def __init__(self, index, data, previous_hash):
        # Номер блоку
        self.index = index

        # Дата створення блоку
        self.timestamp = datetime.datetime.now()

        # Дані, які зберігаються у блоці (наприклад, транзакції або текст)
        self.data = data

        # Хеш попереднього блоку
        self.previous_hash = previous_hash

        # Поточний хеш (генерується при створенні блоку)
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        """
        Метод для обчислення SHA-256 хешу поточного блоку.
        Хеш залежить від: номера, дати, даних і хешу попереднього блоку.
        """
        # Формуємо рядок з усіх основних полів блоку
        block_content = f"{self.index}{self.timestamp}{self.data}{self.previous_hash}"

        # Використовуємо hashlib для створення SHA-256 хешу
        block_hash = hashlib.sha256(block_content.encode()).hexdigest()
        return block_hash


# --- Приклад використання ---
if __name__ == "__main__":
    # Створюємо перший блок (генезис-блок)
    genesis_block = Block(0, "Початковий блок", "0")

    # Створюємо другий блок
    second_block = Block(1, "Тестові дані", genesis_block.hash)

    # Виводимо інформацію
    print(f"Блок №{genesis_block.index}")
    print(f"Дата: {genesis_block.timestamp}")
    print(f"Хеш: {genesis_block.hash}\n")

    print(f"Блок №{second_block.index}")
    print(f"Дата: {second_block.timestamp}")
    print(f"Хеш попереднього: {second_block.previous_hash}")
    print(f"Хеш: {second_block.hash}")
