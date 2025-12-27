import unittest
from accounts import Account, get_share_price

class TestAccount(unittest.TestCase):

    def setUp(self):
        self.account = Account("12345", 1000.00)

    def test_initial_balance(self):
        self.assertEqual(self.account.balance, 1000.00)

    def test_deposit(self):
        self.account.deposit(500.00)
        self.assertEqual(self.account.balance, 1500.00)
        self.assertRaises(ValueError, self.account.deposit, -100)

    def test_withdraw(self):
        self.account.withdraw(300.00)
        self.assertEqual(self.account.balance, 700.00)
        self.assertRaises(ValueError, self.account.withdraw, -100)
        self.assertRaises(ValueError, self.account.withdraw, 800)

    def test_buy_shares(self):
        self.account.buy_shares('AAPL', 2)
        self.assertEqual(self.account.holdings['AAPL'], 2)
        self.assertRaises(ValueError, self.account.buy_shares, 'AAPL', 10)
        self.assertRaises(ValueError, self.account.buy_shares, 'AAPL', -1)

    def test_sell_shares(self):
        self.account.buy_shares('AAPL', 2)
        self.account.sell_shares('AAPL', 2)
        self.assertEqual(self.account.holdings, {})
        self.assertRaises(ValueError, self.account.sell_shares, 'AAPL', 1)
        self.assertRaises(ValueError, self.account.sell_shares, 'AAPL', -1)

    def test_get_portfolio_value(self):
        self.account.buy_shares('AAPL', 2)
        self.assertEqual(self.account.get_portfolio_value(), 1000.00 - 2 * 150.00)

    def test_get_profit_or_loss(self):
        self.account.buy_shares('AAPL', 2)
        expected_profit_loss = (1000.00 - (2 * 150.00)) - 1000.00
        self.assertEqual(self.account.get_profit_or_loss(), expected_profit_loss)

    def test_transactions(self):
        self.account.deposit(500.00)
        self.assertIn("Deposited: 500.0", self.account.get_transactions())
        self.account.withdraw(200.00)
        self.assertIn("Withdrew: 200.0", self.account.get_transactions())

if __name__ == '__main__':
    unittest.main()