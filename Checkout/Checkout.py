class Checkout:

    def __init__(self):
        self.prices = {}
        self.discounts = {}
        self.items = {}
    
    def addItemPrice(self, item, price):
        self.prices[item] = price

    def addItem(self, item):
        if item not in self.prices:
            raise Exception("Bad Item")
        if item in self.items:
            self.items[item] += 1
        else:
            self.items[item] = 1

    def calculateTotal(self):
        total = 0
        for item, cnt in self.items.items():
            total += self.calculateItemTotal(item, cnt)
        return total

    def calculateItemTotal(self, item, cnt):
        if item in self.discounts:
            discount = self.discounts[item]
            if cnt >= discount.nbrItems:
                return self.calculateItemDiscountedTotal(item, cnt, discount)
        return self.prices[item] * cnt

    def addDiscount(self, item, nbrItems, price):
        discount = Discount(nbrItems, price)
        self.discounts[item] = discount

    def calculateItemDiscountedTotal(self, item, cnt, discount):
        total = 0
        nbrofDiscounts = cnt // discount.nbrItems
        total += nbrofDiscounts * discount.price
        remaining = cnt % discount.nbrItems
        total += remaining * self.prices[item]
        return total


class Discount:
    def __init__(self, nbrItems, price):
        self.nbrItems = nbrItems
        self.price = price