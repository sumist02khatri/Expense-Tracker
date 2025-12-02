

# Personal Expense Tracker

## Overview

The Personal Expense Tracker is a command-line application built with Python that helps you log and manage your daily expenses. It allows you to categorize your spending, view summaries, and track your financial habits over time. All your expense data is saved to a file, ensuring your records persist between sessions.

## Features

  * **Add Expense:** Easily log new expenses with details like amount, category, and date (defaults to today if not specified).
  * **Categorization:** Organize your spending into various categories (e.g., Food, Transport, Entertainment).
  * **View Summaries:**
      * See your total spending broken down by category.
      * Get an overall sum of all your expenses.
      * Review your spending trends with daily and monthly summaries.
  * **Data Persistence:** All your expense records are automatically saved to `expenses.json` and loaded when you restart the application, so you never lose your data.

## How to Use

1.  **Save the Code:**
    Save the provided Python code as `expense_tracker.py` (or any other `.py` extension).

2.  **Run the Application:**
    Open your terminal or command prompt, navigate to the directory where you saved `expense_tracker.py`, and run the application using the following command:

    ```bash
    python expense_tracker.py
    ```

3.  **Interact with the Menu:**
    Once the application starts, you'll be presented with a main menu:

    ```
    --- Personal Expense Tracker Menu ---
    1. Add an expense
    2. View summaries
    3. Exit
    Enter your choice:
    ```

      * **To add an expense:** Enter `1` and follow the prompts for amount, category, and date.
      * **To view summaries:** Enter `2` and then choose from the sub-menu options for category, overall, daily, or monthly summaries.
      * **To exit:** Enter `3` to quit the application. Your data will be saved automatically.

## Data Storage

Expense data is stored in a JSON file named `expenses.json` in the same directory as your `expense_tracker.py` script. This file is automatically created if it doesn't exist and updated every time you add a new expense.

## Project Structure

  * `expense_tracker.py`: The main Python script containing all the logic for adding, viewing, and managing expenses, along with file handling.
  * `expenses.json`: (Automatically created) A JSON file that stores your expense records.

## Requirements

  * Python 3.x

## Contributing

Feel free to fork this repository and enhance the expense tracker. Here are some ideas for future improvements:

  * **Edit/Delete Expenses:** Add functionality to modify or remove existing expense records.
  * **Graphical Summaries:** Integrate libraries like `matplotlib` or `seaborn` to visualize spending patterns.
  * **Search/Filter:** Allow users to search for expenses by category, date range, or amount.
  * **Budgeting:** Implement features to set and track budgets for different categories.

-----