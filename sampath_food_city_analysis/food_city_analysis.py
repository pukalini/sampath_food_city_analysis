import pandas as pd
import matplotlib.pyplot as plt
from abc import ABC, abstractmethod
from datetime import datetime
import uuid
from typing import List, Dict
import numpy as np


# --- Data Structures ---
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:  # Used for command history (Clean Coding: Clear naming)
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node


class Stack:  # Used for command execution (Clean Coding: Single responsibility)
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop() if self.items else None


class Queue:  # Available for future extensions (Clean Coding: Extensibility)
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        return self.items.pop(0) if self.items else None


# --- Abstract Factory Pattern for Report Generation (Design Pattern: Abstract Factory) ---
class ReportFactory(ABC):  # OOP: Abstraction
    @abstractmethod
    def create_table(self, data, *args):
        pass

    @abstractmethod
    def create_graph(self, data, *args):
        pass


class MonthlySalesReportFactory(ReportFactory):  # OOP: Inheritance
    def create_table(self, data: pd.DataFrame, branch: str, month_range: str):
        print(f"\nMonthly Sales Report for {branch}")
        print("-" * 50)
        print(f"{'Month':<15} {'Total Sales':>15}")
        print("-" * 50)
        for _, row in data.iterrows():
            print(f"{row['Month']:<15} {row['Total Sales']:>15.2f}")

    def create_graph(self, data: pd.DataFrame, branch: str, month_range: str):
        plt.figure(figsize=(10, 6))
        plt.plot(data['Month'], data['Total Sales'], marker='o')
        plt.title(f"Monthly Sales for {branch} ({month_range})")
        plt.xlabel("Month")
        plt.ylabel("Total Sales (LKR)")
        plt.grid(True)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()


class PriceAnalysisReportFactory(ReportFactory):  # OOP: Inheritance
    def create_table(self, data: pd.DataFrame, product: str, month_range: str):
        print(f"\nPrice Analysis for {product}")
        print("-" * 50)
        print(f"{'Month':<15} {'Unit Price':>15}")
        print("-" * 50)
        for _, row in data.iterrows():
            print(f"{row['Month']:<15} {row['Unit Price']:>15.2f}")

    def create_graph(self, data: pd.DataFrame, product: str, month_range: str):
        plt.figure(figsize=(10, 6))
        plt.plot(data['Month'], data['Unit Price'], marker='o')
        plt.title(f"Price Analysis for {product} ({month_range})")
        plt.xlabel("Month")
        plt.ylabel("Unit Price (LKR)")
        plt.grid(True)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()


class WeeklySalesReportFactory(ReportFactory):  # OOP: Inheritance
    def create_table(self, data: pd.DataFrame, month: str):
        print(f"\nWeekly Sales Analysis for {month}")
        print("-" * 50)
        print(f"{'Week':<15} {'Total Sales':>15}")
        print("-" * 50)
        for _, row in data.iterrows():
            print(f"{row['Week']:<15} {row['Total Sales']:>15.2f}")

    def create_graph(self, data: pd.DataFrame, month: str):
        plt.figure(figsize=(10, 6))
        plt.bar(data['Week'], data['Total Sales'])
        plt.title(f"Weekly Sales for {month}")
        plt.xlabel("Week")
        plt.ylabel("Total Sales (LKR)")
        plt.grid(True)
        plt.tight_layout()
        plt.show()


class ProductPreferenceReportFactory(ReportFactory):  # OOP: Inheritance
    def create_table(self, data: pd.DataFrame, branch: str, month_range: str):
        print(f"\nProduct Preference Analysis for {branch}")
        print("-" * 50)
        print(f"{'Product':<20} {'Total Count':>15}")
        print("-" * 50)
        for _, row in data.iterrows():
            print(f"{row['Product']:<20} {row['Total Count']:>15}")

    def create_graph(self, data: pd.DataFrame, branch: str, month_range: str):
        plt.figure(figsize=(10, 6))
        plt.bar(data['Product'], data['Total Count'])
        plt.title(f"Product Preference for {branch} ({month_range})")
        plt.xlabel("Product")
        plt.ylabel("Total Count")
        plt.xticks(rotation=45)
        plt.grid(True)
        plt.tight_layout()
        plt.show()


class DistributionReportFactory(ReportFactory):  # OOP: Inheritance
    def create_table(self, data: pd.DataFrame, branch: str, month_range: str):
        print(f"\nDistribution Analysis for {branch}")
        print("-" * 80)
        print(f"{'Product':<20} {'Purchase Count':>15} {'Sales Count':>15} {'Distribution %':>15}")
        print("-" * 80)
        for _, row in data.iterrows():
            print(
                f"{row['Product']:<20} {row['Purchase Count']:>15} {row['Sales Count']:>15} {row['Distribution %']:>15.2f}")

    def create_graph(self, data: pd.DataFrame, branch: str, month_range: str):
        plt.figure(figsize=(10, 6))
        bar_width = 0.35
        x = np.arange(len(data['Product']))
        plt.bar(x - bar_width / 2, data['Purchase Count'], bar_width, label='Purchase')
        plt.bar(x + bar_width / 2, data['Sales Count'], bar_width, label='Sales')
        plt.title(f"Distribution Analysis for {branch} ({month_range})")
        plt.xlabel("Product")
        plt.ylabel("Count")
        plt.xticks(x, data['Product'], rotation=45)
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.show()


# --- Singleton Pattern for Data Loader (Design Pattern: Singleton, OOP: Encapsulation) ---
class DataLoader:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DataLoader, cls).__new__(cls)
            cls._instance.data = None
            cls._instance.product_data = None
            cls._instance.distribution_data = None
        return cls._instance

    def load_data(self, file_path: str):
        self.data = pd.read_excel(file_path, sheet_name=None)
        self.product_data = self.data.get('Products')
        self.distribution_data = self.data.get('Distribution')


# --- Command Pattern for Analysis Commands (Design Pattern: Command, SOLID: Single Responsibility) ---
class AnalysisCommand(ABC):  # OOP: Abstraction
    @abstractmethod
    def execute(self):
        pass


class MonthlySalesCommand(AnalysisCommand):  # OOP: Inheritance, Polymorphism
    def __init__(self, branch: str, month_range: str, factory: ReportFactory):
        self.branch = branch
        self.month_range = month_range
        self.factory = factory
        self.data_loader = DataLoader()

    def execute(self):
        df = self.data_loader.data[self.branch]
        df['Date'] = pd.to_datetime(df['Date'])
        df['Month'] = df['Date'].dt.strftime('%Y-%m')
        monthly_data = df.groupby('Month').agg({'Total': 'sum'}).reset_index()
        monthly_data.columns = ['Month', 'Total Sales']

        start_month, end_month = [datetime.strptime(m.strip(), '%B').month for m in self.month_range.split('-')]
        monthly_data = monthly_data[
            (monthly_data['Month'].str.contains('2024')) &
            (monthly_data['Month'].str.split('-').str[1].astype(int).between(start_month, end_month))
            ]

        self.factory.create_table(monthly_data, self.branch, self.month_range)
        self.factory.create_graph(monthly_data, self.branch, self.month_range)


class PriceAnalysisCommand(AnalysisCommand):  # OOP: Inheritance, Polymorphism
    def __init__(self, product: str, month_range: str, factory: ReportFactory):
        self.product = product
        self.month_range = month_range
        self.factory = factory
        self.data_loader = DataLoader()

    def execute(self):
        monthly_prices = []
        for branch, df in self.data_loader.data.items():
            if branch not in ['Products', 'Distribution']:
                df['Date'] = pd.to_datetime(df['Date'])
                df['Month'] = df['Date'].dt.strftime('%Y-%m')
                product_data = df[df['Product'] == self.product]
                monthly_price = product_data.groupby('Month').agg({'Unit Price': 'mean'}).reset_index()
                monthly_prices.append(monthly_price)

        result = pd.concat(monthly_prices).groupby('Month').agg({'Unit Price': 'mean'}).reset_index()
        start_month, end_month = [datetime.strptime(m.strip(), '%B').month for m in self.month_range.split('-')]
        result = result[
            (result['Month'].str.contains('2024')) &
            (result['Month'].str.split('-').str[1].astype(int).between(start_month, end_month))
            ]

        self.factory.create_table(result, self.product, self.month_range)
        self.factory.create_graph(result, self.product, self.month_range)


class WeeklySalesCommand(AnalysisCommand):  # OOP: Inheritance, Polymorphism
    def __init__(self, month: str, factory: ReportFactory):
        self.month = month
        self.factory = factory
        self.data_loader = DataLoader()

    def execute(self):
        weekly_data = []
        for branch, df in self.data_loader.data.items():
            if branch not in ['Products', 'Distribution']:
                df['Date'] = pd.to_datetime(df['Date'])
                df['Week'] = df['Date'].dt.isocalendar().week
                df['Month'] = df['Date'].dt.strftime('%Y-%m')
                month_data = df[df['Month'] == f"2024-{self.month.zfill(2)}"]
                weekly = month_data.groupby('Week').agg({'Total': 'sum'}).reset_index()
                weekly_data.append(weekly)

        result = pd.concat(weekly_data).groupby('Week').agg({'Total': 'sum'}).reset_index()
        result.columns = ['Week', 'Total Sales']

        self.factory.create_table(result, self.month)
        self.factory.create_graph(result, self.month)


class ProductPreferenceCommand(AnalysisCommand):  # OOP: Inheritance, Polymorphism
    def __init__(self, branch: str, month_range: str, factory: ReportFactory):
        self.branch = branch
        self.month_range = month_range
        self.factory = factory
        self.data_loader = DataLoader()

    def execute(self):
        df = self.data_loader.data[self.branch]
        df['Date'] = pd.to_datetime(df['Date'])
        df['Month'] = df['Date'].dt.strftime('%Y-%m')
        start_month, end_month = [datetime.strptime(m.strip(), '%B').month for m in self.month_range.split('-')]
        product_data = df[
            (df['Month'].str.contains('2024')) &
            (df['Month'].str.split('-').str[1].astype(int).between(start_month, end_month))
            ]
        result = product_data.groupby('Product').agg({'Quantity': 'sum'}).reset_index()
        result.columns = ['Product', 'Total Count']

        self.factory.create_table(result, self.branch, self.month_range)
        self.factory.create_graph(result, self.branch, self.month_range)


class DistributionCommand(AnalysisCommand):  # OOP: Inheritance, Polymorphism
    def __init__(self, branch: str, month_range: str, factory: ReportFactory):
        self.branch = branch
        self.month_range = month_range
        self.factory = factory
        self.data_loader = DataLoader()

    def execute(self):
        sales_df = self.data_loader.data[self.branch]
        dist_df = self.data_loader.distribution_data
        sales_df['Date'] = pd.to_datetime(sales_df['Date'])
        sales_df['Month'] = sales_df['Date'].dt.strftime('%Y-%m')
        start_month, end_month = [datetime.strptime(m.strip(), '%B').month for m in self.month_range.split('-')]
        sales_data = sales_df[
            (sales_df['Month'].str.contains('2024')) &
            (sales_df['Month'].str.split('-').str[1].astype(int).between(start_month, end_month))
            ]
        dist_data = dist_df[
            (dist_df['Branch'] == self.branch) &
            (dist_df['Month'].str.contains('2024')) &
            (dist_df['Month'].str.split('-').str[1].astype(int).between(start_month, end_month))
            ]

        sales_summary = sales_data.groupby('Product').agg({'Quantity': 'sum'}).reset_index()
        dist_summary = dist_data.groupby('Product').agg({'Distributed': 'sum'}).reset_index()
        result = pd.merge(sales_summary, dist_summary, on='Product', how='left')
        result['Distribution %'] = (result['Quantity'] / result['Distributed'] * 100).round(2)
        result.columns = ['Product', 'Sales Count', 'Purchase Count', 'Distribution %']

        self.factory.create_table(result, self.branch, self.month_range)
        self.factory.create_graph(result, self.branch, self.month_range)


# --- Adapter Pattern for Data Processing (Design Pattern: Adapter, SOLID: Dependency Inversion) ---
class DataProcessor:
    def process_sales_data(self, df: pd.DataFrame, group_by: str) -> pd.DataFrame:
        return df.groupby(group_by).agg({'Total': 'sum'}).reset_index()


class DataProcessorAdapter:
    def __init__(self, processor: DataProcessor):
        self.processor = processor

    def process(self, df: pd.DataFrame, group_by: str) -> pd.DataFrame:
        return self.processor.process_sales_data(df, group_by)


# --- Main Analysis System (Design Pattern: Bridge, SOLID: Open-Closed) ---
class AnalysisSystem:
    def __init__(self, processor: DataProcessorAdapter):
        self.processor = processor
        self.commands = Stack()  # Data Structure: Stack
        self.history = LinkedList()  # Data Structure: LinkedList

    def execute_command(self, command: AnalysisCommand):
        self.commands.push(command)
        command.execute()
        self.history.append(str(command.__class__.__name__))


# --- Main Application (Clean Coding: Clear structure, SOLID: Single Responsibility) ---
class FoodCityAnalysis:
    def __init__(self, file_path: str):
        self.data_loader = DataLoader()
        self.data_loader.load_data(file_path)
        self.processor = DataProcessorAdapter(DataProcessor())
        self.system = AnalysisSystem(self.processor)
        self.branches = list(self.data_loader.data.keys())
        self.branches.remove('Products')
        self.branches.remove('Distribution')
        self.products = self.data_loader.product_data['Product'].tolist()
        self.valid_months = ['January', 'February', 'March', 'April', 'May', 'June',
                             'July', 'August', 'September', 'October', 'November', 'December']

    def validate_month_range(self, month_range: str) -> bool:
        try:
            start, end = [m.strip() for m in month_range.split('-')]
            return start in self.valid_months and end in self.valid_months
        except:
            return False

    def display_menu(self):
        print("\nSampath Food City Data Analysis System")
        print("1. Monthly Sales Analysis")
        print("2. Price Analysis")
        print("3. Weekly Sales Analysis")
        print("4. Product Preference Analysis")
        print("5. Distribution Analysis")
        print("6. Exit")

    def run(self):
        while True:
            self.display_menu()
            choice = input("Enter your choice (1-6): ")

            if choice == '1':
                branch = input(f"Enter branch name ({', '.join(self.branches)}): ")
                month_range = input("Enter month range (e.g., January - February): ")

                if branch in self.branches and self.validate_month_range(month_range):
                    command = MonthlySalesCommand(
                        branch,
                        month_range,
                        MonthlySalesReportFactory()
                    )
                    self.system.execute_command(command)
                else:
                    print("Invalid branch name or month range!")

            elif choice == '2':
                product = input(f"Enter product name ({', '.join(self.products)}): ")
                month_range = input("Enter month range (e.g., January - February): ")

                if product in self.products and self.validate_month_range(month_range):
                    command = PriceAnalysisCommand(
                        product,
                        month_range,
                        PriceAnalysisReportFactory()
                    )
                    self.system.execute_command(command)
                else:
                    print("Invalid product name or month range!")

            elif choice == '3':
                month = input("Enter month (e.g., January): ")

                if month in self.valid_months:
                    month_num = str(self.valid_months.index(month) + 1).zfill(2)
                    command = WeeklySalesCommand(
                        month_num,
                        WeeklySalesReportFactory()
                    )
                    self.system.execute_command(command)
                else:
                    print("Invalid month!")

            elif choice == '4':
                branch = input(f"Enter branch name ({', '.join(self.branches)}): ")
                month_range = input("Enter month range (e.g., January - February): ")

                if branch in self.branches and self.validate_month_range(month_range):
                    command = ProductPreferenceCommand(
                        branch,
                        month_range,
                        ProductPreferenceReportFactory()
                    )
                    self.system.execute_command(command)
                else:
                    print("Invalid branch name or month range!")

            elif choice == '5':
                branch = input(f"Enter branch name ({', '.join(self.branches)}): ")
                month_range = input("Enter month range (e.g., January - February): ")

                if branch in self.branches and self.validate_month_range(month_range):
                    command = DistributionCommand(
                        branch,
                        month_range,
                        DistributionReportFactory()
                    )
                    self.system.execute_command(command)
                else:
                    print("Invalid branch name or month range!")

            elif choice == '6':
                print("Exiting system...")
                break
            else:
                print("Invalid choice!")


if __name__ == "__main__":
    analysis = FoodCityAnalysis('sampath_food_city_data.xlsx')
    analysis.run()