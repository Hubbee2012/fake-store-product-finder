from datetime import datetime
import tkinter as tk
from tkinter import ttk
import requests
import json
import os

class HistoryLogger:
    def __init__(self, filename="search_history.json"):
        script_dir = os.path.dirname(os.path.abspath(__file__))
        self.filename = os.path.join(script_dir, filename)

    def _load_history(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                return json.load(file)
        except FileNotFoundError:
            return []

    def log_search(self, product_data):
        history = self._load_history()

        record = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "id": product_data.get("id"),
            "title": product_data.get("title"),
            "price": product_data.get("price"),
        }

        history.append(record)

        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(history, file, indent=4)


class ProductFinder:
    BASE_URL = "https://fakestoreapi.com"

    def fetch_by_id(self, item_id):
        url = f"{self.BASE_URL}/products/{item_id}"
        response = requests.get(url)

        if response.status_code == 200 and response.text.strip():
            return response.json()
        return None


def main():
    finder = ProductFinder()
    logger = HistoryLogger()

    print("=" * 45)
    print("Welcome to the Fake Store Product Finder!")
    print("Enter a product ID (1-20) to search, or type 'exit' to quit.")
    print("=" * 45)

    while True:
        user_input = input("\nEnter item ID: ").strip()

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        if not user_input.isdigit():
            print("Invalid input. Please enter a valid numeric ID or 'exit'.")
            continue

        product = finder.fetch_by_id(user_input)

        if product:
            print("\n--- Product Found ---")
            print(f"ID:       {product.get('id')}")
            print(f"Title:    {product.get('title')}")
            print(f"Price:    ${product.get('price'):.2f}")
            print(f"Category: {product.get('category')}")
            print(f"Rating:   {product.get('rating', {}).get('rate')} / 5")
            print("-" * 21)

            logger.log_search(product)
            print("Saved to search_history.json.")
        else:
            print(f"Error: No product found with ID {user_input}.")

class ProductFinderApp:
    def search_product(self):
        item_id = self.id_entry.get().strip()

        if not item_id.isdigit():
            self.result_label.config(text="Please enter a valid numeric ID.")
            return

        product = self.finder.fetch_by_id(item_id)

        if product:
            details = (
                f"ID: {product.get('id')}\n"
                f"Title: {product.get('title')}\n"
                f"Price: ${product.get('price'):.2f}\n"
                f"Category: {product.get('category')}\n"
                f"Rating: {product.get('rating', {}).get('rate')} / 5\n"
                f"Saved to search_history.json."
            )
            self.result_label.config(text=details)
            self.logger.log_search(product)
        else:
            self.result_label.config(text=f"No product found with ID {item_id}.")

    def __init__(self, root):
        self.root = root
        self.root.title("Fake Store Product Finder")
        self.root.geometry("500x500")

        self.id = tk.Label(self.root, text="Enter Product ID:")
        self.id.pack(pady=10)

        self.id_entry = tk.Entry(self.root)
        self.id_entry.pack()

        self.search_btn = tk.Button(self.root, text="Search", command=self.search_product)
        self.search_btn.pack(pady=10)

        self.result_label = tk.Label(self.root, text="", justify="left", wraplength=440)
        self.result_label.pack(pady=15)
        
        # Initialize your backend tools here!
        self.finder = ProductFinder()
        self.logger = HistoryLogger()


if __name__ == "__main__":
    root = tk.Tk()  
    app = ProductFinderApp(root)
    root.mainloop()
    

