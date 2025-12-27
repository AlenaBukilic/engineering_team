import unittest
from accounts import Account, get_share_price


class TestGetSharePrice(unittest.TestCase):
    """Test cases for the get_share_price function."""
    
    def test_get_share_price_aapl(self):
        """Test getting price for AAPL."""
        self.assertEqual(get_share_price('AAPL'), 150.0)
    
    def test_get_share_price_tsla(self):
        """Test getting price for TSLA."""
        self.assertEqual(get_share_price('TSLA'), 700.0)
    
    def test_get_share_price_googl(self):
        """Test getting price for GOOGL."""
        self.assertEqual(get_share_price('GOOGL'), 2800.0)
    
    def test_get_share_price_unknown_symbol(self):
        """Test getting price for an unknown symbol returns 0.0."""
        self.assertEqual(get_share_price('UNKNOWN'), 0.0)


class TestAccountInitialization(unittest.TestCase):
    """Test cases for Account initialization."""
    
    def test_account_init(self):
        """Test account initialization with default values."""
        account = Account()
        self.assertEqual(account.balance, 0.0)
        self.assertEqual(account.holdings, {})
        self.assertEqual(account.transactions, [])
        self.assertEqual(account.initial_deposit, 0.0)


class TestCreateAccount(unittest.TestCase):
    """Test cases for create_account method."""
    
    def test_create_account_with_positive_funds(self):
        """Test creating account with positive initial funds."""
        account = Account()
        account.create_account(10000.0)
        self.assertEqual(account.balance, 10000.0)
        self.assertEqual(account.initial_deposit, 10000.0)
    
    def test_create_account_with_zero_funds(self):
        """Test creating account with zero initial funds."""
        account = Account()
        account.create_account(0.0)
        self.assertEqual(account.balance, 0.0)
        self.assertEqual(account.initial_deposit, 0.0)
    
    def test_create_account_overwrites_previous_balance(self):
        """Test that creating account overwrites previous balance."""
        account = Account()
        account.create_account(5000.0)
        account.create_account(10000.0)
        self.assertEqual(account.balance, 10000.0)
        self.assertEqual(account.initial_deposit, 10000.0)


class TestDepositFunds(unittest.TestCase):
    """Test cases for deposit_funds method."""
    
    def test_deposit_positive_amount(self):
        """Test depositing a positive amount."""
        account = Account()
        account.create_account(1000.0)
        account.deposit_funds(500.0)
        self.assertEqual(account.balance, 1500.0)
    
    def test_deposit_multiple_times(self):
        """Test multiple deposits."""
        account = Account()
        account.create_account(1000.0)
        account.deposit_funds(500.0)
        account.deposit_funds(300.0)
        self.assertEqual(account.balance, 1800.0)
    
    def test_deposit_zero_amount(self):
        """Test depositing zero amount doesn't change balance."""
        account = Account()
        account.create_account(1000.0)
        account.deposit_funds(0.0)
        self.assertEqual(account.balance, 1000.0)
    
    def test_deposit_negative_amount(self):
        """Test depositing negative amount doesn't change balance."""
        account = Account()
        account.create_account(1000.0)
        account.deposit_funds(-500.0)
        self.assertEqual(account.balance, 1000.0)


class TestWithdrawFunds(unittest.TestCase):
    """Test cases for withdraw_funds method."""
    
    def test_withdraw_valid_amount(self):
        """Test withdrawing a valid amount."""
        account = Account()
        account.create_account(1000.0)
        account.withdraw_funds(300.0)
        self.assertEqual(account.balance, 700.0)
    
    def test_withdraw_entire_balance(self):
        """Test withdrawing the entire balance."""
        account = Account()
        account.create_account(1000.0)
        account.withdraw_funds(1000.0)
        self.assertEqual(account.balance, 0.0)
    
    def test_withdraw_more_than_balance(self):
        """Test withdrawing more than balance doesn't change balance."""
        account = Account()
        account.create_account(1000.0)
        account.withdraw_funds(1500.0)
        self.assertEqual(account.balance, 1000.0)
    
    def test_withdraw_zero_amount(self):
        """Test withdrawing zero doesn't change balance."""
        account = Account()
        account.create_account(1000.0)
        account.withdraw_funds(0.0)
        self.assertEqual(account.balance, 1000.0)
    
    def test_withdraw_negative_amount(self):
        """Test withdrawing negative amount doesn't change balance."""
        account = Account()
        account.create_account(1000.0)
        account.withdraw_funds(-500.0)
        self.assertEqual(account.balance, 1000.0)


class TestBuyShares(unittest.TestCase):
    """Test cases for buy_shares method."""
    
    def test_buy_shares_with_sufficient_funds(self):
        """Test buying shares with sufficient funds."""
        account = Account()
        account.create_account(10000.0)
        result = account.buy_shares('AAPL', 10)
        self.assertTrue(result)
        self.assertEqual(account.balance, 10000.0 - (150.0 * 10))
        self.assertEqual(account.holdings['AAPL'], 10)
    
    def test_buy_shares_insufficient_funds(self):
        """Test buying shares with insufficient funds."""
        account = Account()
        account.create_account(100.0)
        result = account.buy_shares('AAPL', 10)
        self.assertFalse(result)
        self.assertEqual(account.balance, 100.0)
        self.assertEqual(account.holdings, {})
    
    def test_buy_shares_multiple_purchases_same_symbol(self):
        """Test buying shares of same symbol multiple times."""
        account = Account()
        account.create_account(10000.0)
        account.buy_shares('AAPL', 5)
        account.buy_shares('AAPL', 3)
        self.assertEqual(account.holdings['AAPL'], 8)
    
    def test_buy_shares_different_symbols(self):
        """Test buying shares of different symbols."""
        account = Account()
        account.create_account(10000.0)
        account.buy_shares('AAPL', 5)
        account.buy_shares('TSLA', 2)
        self.assertEqual(account.holdings['AAPL'], 5)
        self.assertEqual(account.holdings['TSLA'], 2)
    
    def test_buy_shares_transaction_recorded(self):
        """Test that buying shares records a transaction."""
        account = Account()
        account.create_account(10000.0)
        account.buy_shares('AAPL', 10)
        self.assertEqual(len(account.transactions), 1)
        transaction = account.transactions[0]
        self.assertEqual(transaction['type'], 'buy')
        self.assertEqual(transaction['symbol'], 'AAPL')
        self.assertEqual(transaction['quantity'], 10)
        self.assertEqual(transaction['price'], 150.0)
    
    def test_buy_shares_unknown_symbol(self):
        """Test buying shares of unknown symbol (price 0.0)."""
        account = Account()
        account.create_account(10000.0)
        result = account.buy_shares('UNKNOWN', 10)
        self.assertTrue(result)
        self.assertEqual(account.balance, 10000.0)
        self.assertEqual(account.holdings['UNKNOWN'], 10)
    
    def test_buy_shares_exact_balance(self):
        """Test buying shares with exact balance."""
        account = Account()
        account.create_account(1500.0)
        result = account.buy_shares('AAPL', 10)
        self.assertTrue(result)
        self.assertEqual(account.balance, 0.0)
        self.assertEqual(account.holdings['AAPL'], 10)


class TestSellShares(unittest.TestCase):
    """Test cases for sell_shares method."""
    
    def test_sell_shares_with_sufficient_holdings(self):
        """Test selling shares with sufficient holdings."""
        account = Account()
        account.create_account(10000.0)
        account.buy_shares('AAPL', 10)
        balance_before_sell = account.balance
        result = account.sell_shares('AAPL', 5)
        self.assertTrue(result)
        self.assertEqual(account.balance, balance_before_sell + (150.0 * 5))
        self.assertEqual(account.holdings['AAPL'], 5)
    
    def test_sell_shares_insufficient_holdings(self):
        """Test selling shares with insufficient holdings."""
        account = Account()
        account.create_account(10000.0)
        account.buy_shares('AAPL', 5)
        balance_before = account.balance
        result = account.sell_shares('AAPL', 10)
        self.assertFalse(result)
        self.assertEqual(account.balance, balance_before)
        self.assertEqual(account.holdings['AAPL'], 5)
    
    def test_sell_shares_no_holdings(self):
        """Test selling shares when no holdings exist."""
        account = Account()
        account.create_account(10000.0)
        result = account.sell_shares('AAPL', 5)
        self.assertFalse(result)
        self.assertEqual(account.balance, 10000.0)
    
    def test_sell_all_shares_removes_from_holdings(self):
        """Test selling all shares removes symbol from holdings."""
        account = Account()
        account.create_account(10000.0)
        account.buy_shares('AAPL', 10)
        result = account.sell_shares('AAPL', 10)
        self.assertTrue(result)
        self.assertNotIn('AAPL', account.holdings)
    
    def test_sell_shares_transaction_recorded(self):
        """Test that selling shares records a transaction."""
        account = Account()
        account.create_account(10000.0)
        account.buy_shares('AAPL', 10)
        account.sell_shares('AAPL', 5)
        self.assertEqual(len(account.transactions), 2)
        transaction = account.transactions[1]
        self.assertEqual(transaction['type'], 'sell')
        self.assertEqual(transaction['symbol'], 'AAPL')
        self.assertEqual(transaction['quantity'], 5)
        self.assertEqual(transaction['price'], 150.0)
    
    def test_sell_shares_multiple_times(self):
        """Test selling shares multiple times."""
        account = Account()
        account.create_account(10000.0)
        account.buy_shares('AAPL', 10)
        account.sell_shares('AAPL', 3)
        account.sell_shares('AAPL', 2)
        self.assertEqual(account.holdings['AAPL'], 5)


class TestCalculatePortfolioValue(unittest.TestCase):
    """Test cases for calculate_portfolio_value method."""
    
    def test_portfolio_value_only_cash(self):
        """Test portfolio value with only cash."""
        account = Account()
        account.create_account(10000.0)
        self.assertEqual(account.calculate_portfolio_value(), 10000.0)
    
    def test_portfolio_value_with_holdings(self):
        """Test portfolio value with holdings."""
        account = Account()
        account.create_account(10000.0)
        account.buy_shares('AAPL', 10)
        expected_value = account.balance + (10 * 150.0)
        self.assertEqual(account.calculate_portfolio_value(), expected_value)
    
    def test_portfolio_value_multiple_holdings(self):
        """Test portfolio value with multiple holdings."""
        account = Account()
        account.create_account(20000.0)
        account.buy_shares('AAPL', 10)
        account.buy_shares('TSLA', 5)
        expected_value = account.balance + (10 * 150.0) + (5 * 700.0)
        self.assertEqual(account.calculate_portfolio_value(), expected_value)
    
    def test_portfolio_value_after_selling(self):
        """Test portfolio value after selling shares."""
        account = Account()
        account.create_account(10000.0)
        account.buy_shares('AAPL', 10)
        account.sell_shares('AAPL', 5)
        expected_value = account.balance + (5 * 150.0)
        self.assertEqual(account.calculate_portfolio_value(), expected_value)
    
    def test_portfolio_value_empty_account(self):
        """Test portfolio value of empty account."""
        account = Account()
        self.assertEqual(account.calculate_portfolio_value(), 0.0)


class TestCalculateProfitLoss(unittest.TestCase):
    """Test cases for calculate_profit_loss method."""
    
    def test_profit_loss_no_transactions(self):
        """Test profit/loss with no transactions."""
        account = Account()
        account.create_account(10000.0)
        self.assertEqual(account.calculate_profit_loss(), 0.0)
    
    def test_profit_loss_with_holdings(self):
        """Test profit/loss when holding shares."""
        account = Account()
        account.create_account(10000.0)
        account.buy_shares('AAPL', 10)
        profit_loss = account.calculate_profit_loss()
        self.assertEqual(profit_loss, 0.0)
    
    def test_profit_loss_after_deposit(self):
        """Test profit/loss calculation doesn't include deposits after initial."""
        account = Account()
        account.create_account(10000.0)
        account.deposit_funds(5000.0)
        portfolio_value = account.calculate_portfolio_value()
        profit_loss = account.calculate_profit_loss()
        self.assertEqual(profit_loss, portfolio_value - 10000.0)
    
    def test_profit_loss_after_withdrawal(self):
        """Test profit/loss calculation after withdrawal."""
        account = Account()
        account.create_account(10000.0)
        account.withdraw_funds(2000.0)
        profit_loss = account.calculate_profit_loss()
        self.assertEqual(profit_loss, -2000.0)
    
    def test_profit_loss_complex_scenario(self):
        """Test profit/loss with complex trading scenario."""
        account = Account()
        account.create_account(10000.0)
        account.buy_shares('AAPL', 10)
        account.sell_shares('AAPL', 10)
        profit_loss = account.calculate_profit_loss()
        self.assertEqual(profit_loss, 0.0)


class TestReportHoldings(unittest.TestCase):
    """Test cases for report_holdings method."""
    
    def test_report_holdings_empty(self):
        """Test reporting holdings for empty account."""
        account = Account()
        account.create_account(10000.0)
        holdings = account.report_holdings()
        self.assertEqual(holdings, {})
    
    def test_report_holdings_with_shares(self):
        """Test reporting holdings with shares."""
        account = Account()