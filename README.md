# 📚 Library Management System

## Project Information

- **Project Title:** Library Management System
- **Student Name:** Aman Kumar
- **Course:** B.Tech Computer Science and Engineering (Core)
- **Semester:** 1st Semester
- **ERP Number:** RU-26-01843
- **Language:** Python

## Project Description

The Library Management System is a simple console-based Python application used to manage library books.

It allows users to add new books, issue books to members, return books, search for books by title or author, and display all book records with their current status.

Book details are stored permanently in a CSV file named `library.csv` using Python's CSV module.

## Features

1. **Add Book:** Add new books with a unique book ID.
2. **Issue Book:** Issue available books to members.
3. **Return Book:** Return previously issued books.
4. **Search Book:** Search for books by title or author.
5. **Display All Books:** View all books with their current status.
6. **CSV File Handling:** Load and save book records using a CSV file.

## Technologies and Concepts Used

- Python
- Lists and Dictionaries
- Functions
- Conditional Statements
- Loops
- CSV File Handling
- Built-in `csv` and `os` modules

## Project Files

```text
Library-Management-System/
│
├── main.py
├── library.csv
├── README.md
└── Summary.md
```

## Requirements

- Python installed on your system.
- No external libraries are required.

## How to Run the Project

1. Download or clone the project repository.
2. Open the project folder.
3. Make sure `main.py` and `library.csv` are in the same folder.
4. Run the following command:

   ```bash
   python main.py
   ```

5. Select an option from the menu.
6. Follow the instructions displayed on the screen.
7. Select **Exit** to save the book records and close the program.

## Sample Input and Output

### Example 1: View All Books

**Input:**

```text
Choose option (1-6): 5
```

**Output (sample):**

```text
B101 | Python Programming | Reema Thareja | Available
B102 | Data Structures | Seymour Lipschutz | Available
B103 | Digital Logic | Morris Mano | Issued
```

### Example 2: Add a Book

**Input:**

```text
Choose option (1-6): 1
Title: Python Basics
Author: Mark Lutz
```

**Output (sample, when B101-B110 already exist):**

```text
Book added successfully. ID: B111
```

### Example 3: Issue a Book

**Input:**

```text
Choose option (1-6): 2
Book ID: B101
Member: Piya
```

**Output:**

```text
Book issued to Piya
```

### Example 4: Invalid Book ID

**Input:**

```text
Choose option (1-6): 2
Book ID: B999
```

**Output:**

```text
Book ID not found.
```

## Data Storage

All book records are stored in `library.csv`.

Each record contains the following fields:

- Book ID
- Book Title
- Author Name
- Book Status

The CSV file uses a header row:

```csv
id,title,author,status
```

The program reads records using `csv.DictReader()` and saves records using `csv.DictWriter()`. The data is saved when the user selects **Exit**.

The repository includes 10 sample book records when first set up. As books are added, issued, or returned, the updated records are saved to the CSV file on exit.

## Conclusion

This project helped me understand Python programming concepts such as functions, lists, dictionaries, loops, conditional statements, and CSV file handling.

It also improved my logical thinking and practical programming skills.
