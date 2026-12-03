from strategy import Order, NoDiscount, PercentDiscount, FixedDiscount
from chain_of_responsibility import TeamLead, Manager, Director
from iterator import Book, BookShelf


def main():
    print("1. Strategy")
    order = Order(1000, NoDiscount())
    print("Без скидки:", order.getFinalPrice())

    order.setStrategy(PercentDiscount(15))
    print("Скидка 15%:", order.getFinalPrice())

    order.setStrategy(FixedDiscount(300))
    print("Скидка 300 руб.:", order.getFinalPrice())

    print("\n2. Chain of Responsibility")
    teamLead = TeamLead()
    manager = Manager()
    director = Director()
    teamLead.setNext(manager).setNext(director)

    for amount in (5000, 30000, 150000, 500000):
        print(teamLead.approve(amount))

    print("\n3. Iterator")
    shelf = BookShelf()
    shelf.addBook(Book("Мастер и Маргарита", "М. Булгаков"))
    shelf.addBook(Book("Преступление и наказание", "Ф. Достоевский"))
    shelf.addBook(Book("Пикник на обочине", "А. и Б. Стругацкие"))

    for book in shelf:
        print(book)

    first = iter(shelf)
    second = iter(shelf)
    print("Первый итератор:", next(first), "|", next(first))
    print("Второй итератор:", next(second))


if __name__ == "__main__":
    main()
