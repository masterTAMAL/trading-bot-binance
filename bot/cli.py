from rich import print
from rich.console import Console
from rich.prompt import Prompt
from orders import place_order
from validators import validate_order
from logging_config import setup_logging
import logging

setup_logging()
console = Console()

def main():
    console.print("[bold green]🚀 Binance Trading Bot[/bold green]\n")

    symbol = Prompt.ask("Enter Symbol (e.g., BTCUSDT)")
    side = Prompt.ask("Side", choices=["BUY", "SELL"])
    order_type = Prompt.ask("Order Type", choices=["MARKET", "LIMIT"])
    quantity = float(Prompt.ask("Quantity"))

    price = None
    if order_type == "LIMIT":
        price = float(Prompt.ask("Price"))

    try:
        validate_order(symbol, side, order_type, quantity, price)

        console.print("\n[yellow]Placing order...[/yellow]")

        order = place_order(symbol, side, order_type, quantity, price)

        logging.info(order)

        console.print("\n[bold cyan]Order Response:[/bold cyan]")
        console.print(order)

    except Exception as e:
        logging.error(str(e))
        console.print(f"[bold red]Error: {e}[/bold red]")

if __name__ == "__main__":
    main()