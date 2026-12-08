class Car:
    def __init__(self, make, model, sticker_price):
        self._make = make
        self._model = model
        self._sticker_price = sticker_price

    def make(self):
        return self._make

    def model(self):
        return self._model

    def sticker_price(self):
        return self._sticker_price

    def discount_price(self):
        return self.sticker_price() * 0.90


class Sportcar(Car):
    def SportWheels(self, option):
        return 1000 if option == "Y" else 0

    def SportEngine(self, option):
        return 3000 if option == "Y" else 0

    def SportInterior(self, option):
        return 2000 if option == "Y" else 0

    def updated_price(self, wheels, engine, interior):
        return (self.discount_price() + self.SportWheels(wheels)
                + self.SportEngine(engine) + self.SportInterior(interior))


def main():
    cars = [Car("Honda", "Civic", 25000), Car("Toyota", "Corolla", 24000)]
    sportcars = [Sportcar("Ford", "Mustang", 40000), Sportcar("Mazda", "MX-5", 35000)]

    for car in cars:
        print(f"{car.make()} {car.model()} | Sticker: ${car.sticker_price():,.2f} | "
              f"Discounted: ${car.discount_price():,.2f}")

    print("\nOptions and updated prices")
    print("Wheels  Engine  Interior     Mustang        MX-5")
    for wheels in ("N", "Y"):
        for engine in ("N", "Y"):
            for interior in ("N", "Y"):
                mustang_price = sportcars[0].updated_price(wheels, engine, interior)
                mazda_price = sportcars[1].updated_price(wheels, engine, interior)
                print(f"{wheels:<8}{engine:<8}{interior:<10}"
                      f"${mustang_price:>10,.2f} ${mazda_price:>10,.2f}")


if __name__ == "__main__":
    main()
