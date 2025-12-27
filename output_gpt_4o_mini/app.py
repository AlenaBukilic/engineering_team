from accounts import Account
import gradio as gr

# Initialize the account for demonstration
account = Account(account_id="user1", initial_deposit=1000)

def create_account(initial_deposit):
    global account
    account = Account(account_id="user1", initial_deposit=float(initial_deposit))
    return f"Account created with initial deposit: {initial_deposit}"

def deposit_funds(amount):
    account.deposit(float(amount))
    return f"Deposited: {amount}, New Balance: {account.balance}"

def withdraw_funds(amount):
    try:
        account.withdraw(float(amount))
        return f"Withdrew: {amount}, New Balance: {account.balance}"
    except ValueError as e:
        return str(e)

def buy_shares(symbol, quantity):
    try:
        account.buy_shares(symbol, int(quantity))
        return f"Bought {quantity} shares of {symbol}, New Balance: {account.balance}"
    except ValueError as e:
        return str(e)

def sell_shares(symbol, quantity):
    try:
        account.sell_shares(symbol, int(quantity))
        return f"Sold {quantity} shares of {symbol}, New Balance: {account.balance}"
    except ValueError as e:
        return str(e)

def portfolio_value():
    return f"Total Portfolio Value: {account.get_portfolio_value()}"

def profit_or_loss():
    return f"Profit/Loss: {account.get_profit_or_loss()}"

def report_holdings():
    return account.get_holdings()

def list_transactions():
    return account.get_transactions()

# Gradio UI
with gr.Blocks() as demo:
    gr.Markdown("## Trading Simulation Platform")
    
    with gr.Row():
        initial_deposit = gr.Number(label="Initial Deposit")
        create_button = gr.Button("Create Account")
        create_output = gr.Textbox(label="Status", interactive=False)
        create_button.click(create_account, inputs=initial_deposit, outputs=create_output)
        
    with gr.Row():
        deposit_amount = gr.Number(label="Deposit Amount")
        deposit_button = gr.Button("Deposit")
        deposit_output = gr.Textbox(label="Status", interactive=False)
        deposit_button.click(deposit_funds, inputs=deposit_amount, outputs=deposit_output)

    with gr.Row():
        withdraw_amount = gr.Number(label="Withdrawal Amount")
        withdraw_button = gr.Button("Withdraw")
        withdraw_output = gr.Textbox(label="Status", interactive=False)
        withdraw_button.click(withdraw_funds, inputs=withdraw_amount, outputs=withdraw_output)

    with gr.Row():
        buy_symbol = gr.Textbox(label="Buy Symbol (e.g., AAPL)")
        buy_quantity = gr.Number(label="Buy Quantity")
        buy_button = gr.Button("Buy Shares")
        buy_output = gr.Textbox(label="Status", interactive=False)
        buy_button.click(buy_shares, inputs=[buy_symbol, buy_quantity], outputs=buy_output)

    with gr.Row():
        sell_symbol = gr.Textbox(label="Sell Symbol (e.g., AAPL)")
        sell_quantity = gr.Number(label="Sell Quantity")
        sell_button = gr.Button("Sell Shares")
        sell_output = gr.Textbox(label="Status", interactive=False)
        sell_button.click(sell_shares, inputs=[sell_symbol, sell_quantity], outputs=sell_output)

    with gr.Row():
        portfolio_button = gr.Button("Portfolio Value")
        portfolio_output = gr.Textbox(label="Portfolio Value", interactive=False)
        portfolio_button.click(portfolio_value, outputs=portfolio_output)

    with gr.Row():
        profit_loss_button = gr.Button("Profit/Loss")
        profit_loss_output = gr.Textbox(label="Profit/Loss", interactive=False)
        profit_loss_button.click(profit_or_loss, outputs=profit_loss_output)

    with gr.Row():
        holdings_button = gr.Button("Report Holdings")
        holdings_output = gr.Textbox(label="Holdings", interactive=False)
        holdings_button.click(report_holdings, outputs=holdings_output)

    with gr.Row():
        transactions_button = gr.Button("List Transactions")
        transactions_output = gr.Textbox(label="Transactions", interactive=False)
        transactions_button.click(list_transactions, outputs=transactions_output)

# Launch the UI
if __name__ == "__main__":
    demo.launch()