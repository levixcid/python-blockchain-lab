from blockchain import Block  # Імпорт класу Block з попереднього файлу

class Blockchain:
    def __init__(self):
        # Список усіх блоків у ланцюгу
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        """
        Створює перший (початковий) блок у ланцюгу.
        """
        return Block(0, "Початковий блок (генезис)", "0")

    def get_last_block(self):
        """
        Повертає останній блок у ланцюгу.
        """
        return self.chain[-1]

    def add_block(self, data):
        """
        Створює новий блок і додає його до ланцюга.
        """
        previous_block = self.get_last_block()
        new_index = previous_block.index + 1
        new_block = Block(new_index, data, previous_block.hash)
        self.chain.append(new_block)

    def show_chain(self):
        """
        Виводить інформацію про всі блоки у ланцюгу в зручному форматі.
        """
        print("\n==================== БЛОКЧЕЙН ====================\n")
        for block in self.chain:
            print(f"🔹 Блок №{block.index}")
            print(f"📅 Дата створення: {block.timestamp}")
            print(f"📦 Дані: {block.data}")
            print(f"🔗 Хеш попереднього блоку: {block.previous_hash}")
            print(f"🧩 Хеш цього блоку: {block.hash}")
            print("-" * 60)
        print("\n=================================================\n")

    def is_chain_valid(self):
        """
        Перевіряє цілісність ланцюга блоків.
        Повертає True, якщо всі блоки мають коректні хеші.
        """
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]

            # Перевірка, чи хеш блоку відповідає обчисленому значенню
            if current_block.hash != current_block.calculate_hash():
                print(f" Помилка: Хеш блоку №{current_block.index} змінено!")
                return False

            # Перевірка, чи хеш попереднього блоку збігається з полем previous_hash
            if current_block.previous_hash != previous_block.hash:
                print(f" Помилка: порушено зв’язок між блоками №{previous_block.index} і №{current_block.index}!")
                return False

        print(" Ланцюг цілісний. Усі хеші співпадають.")
        return True


# --- Приклад використання ---
if __name__ == "__main__":
    blockchain = Blockchain()

    # Додаємо кілька блоків
    blockchain.add_block("Транзакції за день 1")
    blockchain.add_block("Транзакції за день 2")
    blockchain.add_block("Транзакції за день 3")

    # Виводимо весь ланцюг
    blockchain.show_chain()

    # Перевіряємо цілісність (спочатку все гаразд)
    blockchain.is_chain_valid()

    # Штучно зіпсуємо один блок
    blockchain.chain[2].data = "Змінені дані!"
    print("\nПісля зміни даних у блоці №2:")
    blockchain.is_chain_valid()

    # Додаємо кілька тестових блоків з ігровими подіями
    blockchain.add_block("Гравець Nazar отримав рівень 15 у Dota 2")
    blockchain.add_block("Команда Radiant перемогла у матчі 42-31")
    blockchain.add_block("Гравець Lena відкрила рідкісний предмет у CS2")
    blockchain.add_block("Клан NightWolves виграв турнір у Minecraft PvP")
    blockchain.add_block("Гравець Miku побудувала нову базу в Minecraft")

    # Виводимо повний ланцюг блоків
    blockchain.show_chain()

    # Перевіряємо цілісність ланцюга
    blockchain.is_chain_valid()

