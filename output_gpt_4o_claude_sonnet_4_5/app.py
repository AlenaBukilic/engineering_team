import gradio as gr
from accounts import Account

account = Account()

def create_account_ui(initial_funds):
    try:
        initial_funds = float(initial_funds)
        account.create_account(initial_funds)
        return f"Account created successfully with initial deposit: ${initial_funds:.2f}"
    except Exception as e:
        return f"Error: {str(e)}"

def deposit_ui(amount):
    try:
        amount = float(amount)
        account.deposit_funds(amount)
        return f"Deposited ${amount:.2f}. New balance: ${account.balance:.2f}"
    except Exception as e:
        return f"Error: {str(e)}"

def withdraw_ui(amount):
    try:
        amount = float(amount)
        old_balance = account.balance
        account.withdraw_funds(amount)
        if account.balance < old_balance:
            return f"Withdrew ${amount:.2f}. New balance: ${account.balance:.2f}"
        else:
            return f"Withdrawal failed. Insufficient funds or invalid amount."
    except Exception as e:
        return f"Error: {str(e)}"

def buy_shares_ui(symbol, quantity):
    try:
        quantity = int(quantity)
        success = account.buy_shares(symbol, quantity)
        if success:
            return f"Successfully bought {quantity} shares of {symbol}. New balance: ${account.balance:.2f}"
        else:
            return f"Purchase failed. Insufficient funds."
    except Exception as e:
        return f"Error: {str(e)}"

def sell_shares_ui(symbol, quantity):
    try:
        quantity = int(quantity)
        success = account.sell_shares(symbol, quantity)
        if success:
            return f"Successfully sold {quantity} shares of {symbol}. New balance: ${account.balance:.2f}"
        else:
            return f"Sale failed. Insufficient shares."
    except Exception as e:
        return f"Error: {str(e)}"

def view_portfolio_ui():
    portfolio_value = account.calculate_portfolio_value()
    profit_loss = account.calculate_profit_loss()
    return f"Portfolio Value: ${portfolio_value:.2f}\nProfit/Loss: ${profit_loss:.2f}\nCash Balance: ${account.balance:.2f}"

def view_holdings_ui():
    holdings = account.report_holdings()
    if not holdings:
        return "No holdings"
    result = "Current Holdings:\n"
    for symbol, quantity in holdings.items():
        result += f"{symbol}: {quantity} shares\n"
    return result

def view_transactions_ui():
    transactions = account.report_transactions()
    if not transactions:
        return "No transactions"
    result = "Transaction History:\n"
    for i, trans in enumerate(transactions, 1):
        result += f"{i}. {trans['type'].upper()} {trans['quantity']} {trans['symbol']} @ ${trans['price']:.2f}\n"
    return result

with gr.Blocks(title="Trading Account Demo") as demo:
    gr.Markdown("# Trading Account Management System")
    gr.Markdown("A simple demo for account management, deposits, withdrawals, and share trading.")
    
    with gr.Tab("Account Setup"):
        gr.Markdown("### Create Account")
        initial_funds_input = gr.Number(label="Initial Deposit Amount", value=10000)
        create_btn = gr.Button("Create Account")
        create_output = gr.Textbox(label="Result")
        create_btn.click(create_account_ui, inputs=initial_funds_input, outputs=create_output)
    
    with gr.Tab("Funds Management"):
        gr.Markdown("### Deposit Funds")
        deposit_input = gr.Number(label="Deposit Amount", value=1000)
        deposit_btn = gr.Button("Deposit")
        deposit_output = gr.Textbox(label="Result")
        deposit_btn.click(deposit_ui, inputs=deposit_input, outputs=deposit_output)
        
        gr.Markdown("### Withdraw Funds")
        withdraw_input = gr.Number(label="Withdrawal Amount", value=500)
        withdraw_btn = gr.Button("Withdraw")
        withdraw_output = gr.Textbox(label="Result")
        withdraw_btn.click(withdraw_ui, inputs=withdraw_input, outputs=withdraw_output)
    
    with gr.Tab("Trading"):
        gr.Markdown("### Buy Shares")
        gr.Markdown("Available symbols: AAPL ($150), TSLA ($700), GOOGL ($2800)")
        buy_symbol = gr.Textbox(label="Stock Symbol", value="AAPL")
        buy_quantity = gr.Number(label="Quantity", value=10)
        buy_btn = gr.Button("Buy Shares")
        buy_output = gr.Textbox(label="Result")
        buy_btn.click(buy_shares_ui, inputs=[buy_symbol, buy_quantity], outputs=buy_output)
        
        gr.Markdown("### Sell Shares")
        sell_symbol = gr.Textbox(label="Stock Symbol", value="AAPL")
        sell_quantity = gr.Number(label="Quantity", value=5)
        sell_btn = gr.Button("Sell Shares")
        sell_output = gr.Textbox(label="Result")
        sell_btn.click(sell_shares_ui, inputs=[sell_symbol, sell_quantity], outputs=sell_output)
    
    with gr.Tab("Reports"):
        gr.Markdown("### Portfolio Summary")
        portfolio_btn = gr.Button("View Portfolio Value & P/L")
        portfolio_output = gr.Textbox(label="Portfolio Information")
        portfolio_btn.click(view_portfolio_ui, outputs=portfolio_output)
        
        gr.Markdown("### Holdings")
        holdings_btn = gr.Button("View Current Holdings")
        holdings_output = gr.Textbox(label="Holdings")
        holdings_btn.click(view_holdings_ui, outputs=holdings_output)
        
        gr.Markdown("### Transaction History")
        transactions_btn = gr.Button("View Transactions")
        transactions_output = gr.Textbox(label="Transactions")
        transactions_btn.click(view_transactions_ui, outputs=transactions_output)

if __name__ == "__main__":
    demo.launch()