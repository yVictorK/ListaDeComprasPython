# Shopping List Manager (Python)

A simple **command-line shopping list manager** built in **Python** that allows users to organize and manage products in a personal shopping list.

The program provides an interactive menu where users can **add products, remove items, search for products, and visualize the entire list** directly from the terminal.

This project was developed as an **introductory Python programming exercise**, focusing on practicing fundamental programming concepts such as data structures, loops, conditional logic, and user input handling.

## Tech Stack

* Python
* Standard Python libraries
* Command-line interface (CLI)

## About

This project implements a **shopping list management system** that runs in the terminal. The application allows users to maintain a list of products they plan to buy, storing basic information such as product name, quantity, unit of measurement, and a description.

Products are stored in memory using **Python lists and dictionaries**, allowing the program to simulate a simple data management system without requiring a database.

Each product receives a **unique incremental ID**, which makes it possible to easily identify and remove items from the list.

The interface is designed to be simple and intuitive, making it easy to navigate through the available options and manage the shopping list.

## Features

The application includes the following functionalities:

* Add new products to the shopping list
* Assign a unique ID to each product
* Store product name, quantity, unit of measurement, and description
* Remove products using their ID
* Search for products by name or partial name
* Display the complete shopping list
* Input validation for menu options and product data

## Supported Units of Measurement

When adding a product, the user can choose between different units of measurement, including:

* Kilogram
* Gram
* Liter
* Milliliter
* Unit
* Meter
* Centimeter

These options allow the shopping list to handle different types of items such as food, liquids, and household products.

## Program Flow

The program runs inside a continuous loop and repeatedly displays a menu with the available actions.

Users can:

1. View the current shopping list.
2. Add a new product with quantity and description.
3. Remove an existing product using its ID.
4. Search for products by typing part of their name.
5. Exit the program when finished.

Before displaying the menu, the program prints the **current shopping list**, allowing users to quickly check which products are already registered.

## Learning Goals

This project was created to practice core Python programming concepts, including:

* Lists and dictionaries for data storage
* Conditional statements (`if`, `elif`, `else`)
* Loops (`while` and `for`)
* User input handling with `input()`
* Data validation
* String manipulation using `.lower()` and `.upper()`
* Basic data management logic

These concepts are fundamental for building larger Python applications.

## Running the Project

To run the project locally, make sure **Python is installed** on your system.

Clone the repository:

```bash
# Clone the repository
git clone https://github.com/yVictorK/ListaDeComprasPython.git
```

Enter the project directory:

```bash
cd ListaDeComprasPython
```

Run the program:

```bash
python lista_de_compras.py
```

The program will start in the terminal and display the interactive shopping list menu.

## Educational Context

This project was developed as an **introductory programming exercise** to practice Python fundamentals and demonstrate how basic programming structures can be used to build a functional command-line application.

## Author

Victor Kossmann
