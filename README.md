# Fake Store Product Finder

A desktop and command-line product lookup application built with Python, `requests`, and `tkinter` that fetches live product data from the Fake Store REST API and logs search history to JSON.

## Features
* **REST API Integration:** Fetches real-time product details (title, price, category, and customer rating) by product ID via `fakestoreapi.com`.
* **Tkinter Desktop GUI:** Clean graphical interface (`ProductFinderApp`) with input validation and dynamic result formatting.
* **Persistent JSON Logging:** Automatically records every lookup with a timestamp into `search_history.json` using an object-oriented `HistoryLogger` class.
* **Dual Interface:** Includes both a GUI mode (default) and a built-in CLI (`main()`) fallback.

## Requirements & How to Run
1. Install the `requests` library:
   ```bash
   pip install requests
   ```
2. Run the application:
   ```bash
   python3 Product_Finder.py
   ```
