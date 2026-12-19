PORTAL_NAME = "PIXELVERSE"


class Player:
    def __init__(self, username, age, genre):
        self.username = username
        self.age = age
        self.level = 1
        self.points = 0
        self.favorite_genre = genre
        self.status = "Активний"
        self.__balance = 100.0

    def show_profile(self):
        print("\n--- ПРОФІЛЬ ГРАВЦЯ ---")
        print("Ім'я:", self.username)
        print("Вік:", self.age)
        print("Рівень:", self.level)
        print("Бали:", self.points)
        print("Баланс:", self.__balance, "грн")
        print("Улюблений жанр:", self.favorite_genre)
        print("Статус:", self.status)

    def add_points(self, amount):
        if amount > 0:
            self.points = self.points + amount
            self.level = self.points // 100 + 1

    def get_balance(self):
        return self.__balance

    def add_money(self, amount):
        if amount > 0:
            self.__balance = self.__balance + amount
            return True
        else:
            return False

    def pay(self, price):
        if price <= self.__balance:
            self.__balance = self.__balance - price
            return True
        else:
            return False


class PremiumPlayer(Player):
    def __init__(self, username, age, genre):
        super().__init__(username, age, genre)
        self.status = "Преміум"
        self.bonus = 2

    def show_profile(self):
        super().show_profile()
        print("Преміум-бонус: бали x", self.bonus)

    def add_points(self, amount):
        super().add_points(amount * self.bonus)


class Game:
    def __init__(self, title, genre, age_limit, rating, price=0.0):
        self.title = title
        self.genre = genre
        self.age_limit = age_limit
        self.rating = rating
        self.players_online = 0
        self.is_available = True
        self.price = price

    def show_info(self):
        print("Назва:", self.title)
        print("Жанр:", self.genre)
        print("Вікове обмеження:", self.age_limit, "+")
        print("Рейтинг:", self.rating, "/ 10")

        if self.price == 0:
            print("Ціна: Безкоштовно")
        else:
            print("Ціна:", self.price, "грн")

        print("Гравців онлайн:", self.players_online)

        if self.is_available:
            print("Доступність: Так")
        else:
            print("Доступність: Ні")

    def update_rating(self, new_rating):
        if new_rating >= 0 and new_rating <= 10:
            average = (self.rating + new_rating) / 2
            self.rating = round(average, 1)

    def toggle_availability(self):
        self.is_available = not self.is_available


class GameSession:
    def __init__(self, session_id, player, game):
        self.session_id = session_id
        self.player = player
        self.game = game
        self.duration = 0
        self.score = 0
        self.status = "Активний"

    def finish(self, duration, score):
        self.duration = duration
        self.score = score
        self.status = "Завершений"
        self.player.add_points(score)
        if self.game.players_online > 0:
            self.game.players_online = self.game.players_online - 1

    def cancel(self):
        self.status = "Скасований"
        if self.game.players_online > 0:
            self.game.players_online = self.game.players_online - 1

    def show_summary(self):
        print("Сеанс №", self.session_id,
              "| Гравець:", self.player.username,
              "| Гра:", self.game.title,
              "| Час:", self.duration, "хв",
              "| Бали:", self.score,
              "| Статус:", self.status)


class GameLibrary:
    def __init__(self):
        self.games = [
            Game("Minecraft", "Пісочниця", 7, 9.5, 299.0),
            Game("The Sims 4", "Симулятор", 12, 9.0, 0.0),
            Game("Stardew Valley", "Пригоди", 7, 9.2, 199.0),
            Game("Roblox", "Пригоди", 7, 8.5, 0.0),
            Game("Terraria", "Пісочниця", 7, 9.0, 149.0),
            Game("Among Us", "Пригоди", 7, 8.0, 99.0),
        ]
        self.total_games = len(self.games)
        self.categories = ["Пригоди", "Симулятор", "Пісочниця"]
        self.owner = PORTAL_NAME
        self.is_open = True
        self.version = "1.0"
        self.featured_game = "Minecraft"

    def show_catalog(self):
        print("\n========== КАТАЛОГ ІГОР ==========")
        print("Портал:", self.owner, "| Версія:", self.version)
        print("Рекомендована гра:", self.featured_game)
        print("Кількість ігор:", self.total_games)

        number = 1
        for game in self.games:
            print("\nГра №", number)
            game.show_info()
            number = number + 1

    def add_game(self, game):
        self.games.append(game)
        self.total_games = len(self.games)
        if game.genre not in self.categories:
            self.categories.append(game.genre)

    def find_game(self, title):
        for game in self.games:
            if game.title.lower() == title.lower():
                return game
        return None


class Review:
    def __init__(self, author, game_title, rating, comment):
        self.author = author
        self.game_title = game_title
        self.rating = rating
        self.comment = comment
        self.likes = 0
        self.is_published = True

    def show_review(self):
        print("\nГра:", self.game_title)
        print("Автор:", self.author)
        print("Оцінка:", self.rating, "/ 10")
        print("Відгук:", self.comment)
        print("Вподобання:", self.likes)
        if self.is_published:
            print("Опубліковано: Так")
        else:
            print("Опубліковано: Ні")

    def add_like(self):
        self.likes = self.likes + 1

    def toggle_publish(self):
        self.is_published = not self.is_published


def main():
    print("Ласкаво просимо до порталу", PORTAL_NAME, "!")

    username = input("Введіть ваше ім'я: ")
    age = int(input("Введіть ваш вік: "))
    genre = input("Ваш улюблений жанр: ")

    premium = input("У вас преміум-акаунт? (так/ні): ")
    if premium.lower() == "так":
        player = PremiumPlayer(username, age, genre)
    else:
        player = Player(username, age, genre)
    library = GameLibrary()
    sessions = []
    reviews = []

    while True:
        print("\n========== МЕНЮ ==========")
        print("1. Показати профіль")
        print("2. Показати каталог ігор")
        print("3. Поповнити баланс")
        print("4. Зіграти в гру")
        print("5. Залишити відгук")
        print("6. Показати відгуки")
        print("7. Історія ігрових сеансів")
        print("0. Вихід")
        choice = input("Ваш вибір: ")

        if choice == "1":
            player.show_profile()

        elif choice == "2":
            library.show_catalog()

        elif choice == "3":
            amount = float(input("Сума поповнення (грн): "))
            success = player.add_money(amount)
            if success:
                print("Баланс поповнено! Тепер:", player.get_balance(), "грн")
            else:
                print("Сума має бути більшою за 0.")

        elif choice == "4":
            title = input("Назва гри: ")
            game = library.find_game(title)

            if game is None:
                print("Такої гри немає в каталозі.")
            elif not game.is_available:
                print("Гра зараз недоступна.")
            elif player.age < game.age_limit:
                print("Ця гра доступна з", game.age_limit, "років.")
            elif not player.pay(game.price):
                print("Недостатньо коштів на балансі.")
            else:
                game.players_online = game.players_online + 1

                session = GameSession(len(sessions) + 1, player, game)
                sessions.append(session)

                print("Ви граєте в", game.title, "...")
                duration = int(input("Скільки хвилин ви грали? "))
                score = int(input("Скільки балів набрали? "))

                session.finish(duration, score)
                session.show_summary()
                print("Ваш рівень:", player.level)

        elif choice == "5":
            title = input("Назва гри: ")
            game = library.find_game(title)
            if game is None:
                print("Такої гри немає в каталозі.")
            else:
                rating = float(input("Оцінка (0-10): "))
                comment = input("Ваш коментар: ")
                review = Review(player.username, game.title, rating, comment)
                reviews.append(review)
                game.update_rating(rating)
                print("Дякуємо за відгук!")

        elif choice == "6":
            if len(reviews) == 0:
                print("Відгуків поки немає.")
            for review in reviews:
                review.show_review()

        elif choice == "7":
            if len(sessions) == 0:
                print("Ви ще не грали.")
            for session in sessions:
                session.show_summary()

        elif choice == "0":
            print("До побачення,", player.username, "!")
            break

        else:
            print("Невірний вибір, спробуйте ще раз.")


main()
