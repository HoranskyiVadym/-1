from rich.console import Console
from rich.panel import Panel

def run_demo():
    console = Console(record=True)
    console.print(Panel("Rich panel demo", title="Lab 4"))
    return console.export_text().strip()
  
