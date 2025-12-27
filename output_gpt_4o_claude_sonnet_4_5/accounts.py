from typing import List, Dict

def get_share_price(symbol: str) -> float:
    """Mock implementation that returns fixed prices for demonstration."""
    prices = {'AAPL': 150.0, 'TSLA': 700.0, 'GOOGL': 2800.0}
    return prices.get(symbol, 0.0)

class Account:
    """Represents an individual user account for trading simulation."""
    
    def __init__(self) -> None:
        """Initializes a new user account with zero balance, empty holdings, and no transactions."""
        self.balance = 0.0
        self.holdings = {}
        self.transactions = []
        self.initial_deposit = 0.0
    
    def create_account(self, initial_funds: float) -> None:
        """Sets up a new account with an initial deposit."""
        self.balance = initial_funds
        self.initial_deposit = initial_funds
    
    def deposit_funds(self, amount: float) -> None:
        """Deposits funds into the account."""
        if amount > 0:
            self.balance += amount
    
    def withdraw_funds(self, amount: float) -> None:
        """Withdraws funds from the account, ensures no negative balance."""
        if 0 < amount <= self.balance:
            self.balance -= amount
    
    def buy_shares(self, symbol: str, quantity: int) -> bool:
        """Attempts to purchase a certain quantity of shares for a given company symbol.
        Returns True if successful, False otherwise."""
        price_per_share = get_share_price(symbol)
        total_price = price_per_share * quantity
        if total_price <= self.balance:
            self.balance -= total_price
            self.holdings[symbol] = self.holdings.get(symbol, 0) + quantity
            transaction = {'type': 'buy', 'symbol': symbol, 'quantity': quantity, 'price': price_per_share}
            self.transactions.append(transaction)
            return True
        return False
    
    def sell_shares(self, symbol: str, quantity: int) -> bool:
        """Attempts to sell a certain quantity of shares for a given company symbol.
        Returns True if successful, False otherwise."""
        if self.holdings.get(symbol, 0) >= quantity:
            price_per_share = get_share_price(symbol)
            total_sale = price_per_share * quantity
            self.balance += total_sale
            self.holdings[symbol] -= quantity
            if self.holdings[symbol] == 0:
                del self.holdings[symbol]
            transaction = {'type': 'sell', 'symbol': symbol, 'quantity': quantity, 'price': price_per_share}
            self.transactions.append(transaction)
            return True
        return False
    
    def calculate_portfolio_value(self) -> float:
        """Calculates the current total value of the investment portfolio."""
        value = self.balance
        for symbol, quantity in self.holdings.items():
            value += quantity * get_share_price(symbol)
        return value
    
    def calculate_profit_loss(self) -> float:
        """Calculates the profit or loss from the initial deposit."""
        current_value = self.calculate_portfolio_value()
        return current_value - self.initial_deposit
    
    def report_holdings(self) -> Dict[str, int]:
        """Returns the user's current holdings."""
        return self.holdings.copy()
    
    def report_transactions(self) -> List[Dict]:
        """Returns the list of transactions made by the user."""
        return self.transactions.copy()