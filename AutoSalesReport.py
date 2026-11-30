# Member ID: 50013
import csv
from pathlib import Path


DATA_FILE = Path(__file__).with_name("AutoSales.txt")
SUMMARY_FILE = Path(__file__).with_name("SalesSummary.txt")
MIN_INVOICE = 5001
MAX_INVOICE = 5150
CANCELLED_INVOICES = {5023, 5087}


class Sale:
    """A vehicle sale associated with an invoice."""

    def __init__(self, invoice, salesperson, make, model, year, price):
        self.invoice = invoice
        self.salesperson = salesperson
        self.make = make
        self.model = model
        self.year = year
        self.price = price


invoices = {}
salespeople = {}
revenue = {}


def load_sales_data():
    """Load valid sales and calculate salesperson and make totals."""
    invoices.clear()
    salespeople.clear()
    revenue.clear()
