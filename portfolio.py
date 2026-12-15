import Stock from stock

class Portfolio:
    def __init__(self, stocks):
        # the portfolio saves the collection of Stocks for easy check
        self.stocks: Stock[] = stocks
        # for every stock in the portfolio we have a quantity and the allocation
        self.position: dict() = {} # {ticker: {qty: float, weight: float}}

    def rebalance(self):
        '''
        we calculate the new value of the porfolio based on the last price of each stock,
        then the quantity needed to reach the expected allocation, and based on the difference of
        that quantity and the current, we need to buy or sell
        '''
        value = sum(self.position[s.ticker].qty * s.current_price for s in self.stocks)

        for stock in self.stocks:
            price = stock.current_price()
            position = self.position[stock.ticker]
            new_qty = (position.weight * value) / price
            delta = new_qty - position.qty

            if delta > 0:
                print(f"Buy {delta * price} of stock {stock.ticker}")
            elif delta < 0:
                print(f"Sell {delta * price} of stock {stock.ticker}")

    def apply_rebalance(self):
        pass
