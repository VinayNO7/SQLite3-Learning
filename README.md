# SQLite3 Demo in Python

This project is a beginner-friendly demonstration of using **SQLite3** with Python.  
It shows how to create a database, define a table, perform CRUD operations, and fetch table metadata.

---

## 📌 Features
- Create a database (`demo.db`) automatically.
- Create a `students` table with columns:
  - `id` (Primary Key, Auto Increment)
  - `name` (Text, Not Null)
  - `age` (Integer)
  - `grade` (Text)
- Perform CRUD operations:
  - **Insert** a new student record.
  - **Update** an existing student’s grade.
  - **Delete** a student record.
  - **Select** all records from the table.
- Fetch **table metadata** using `PRAGMA table_info`.
- Drop the table at the end for cleanup.

---

## 🚀 How to Run
1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/sqlite3-demo.git
   cd sqlite3-demo
2.Run the script
```bash
  python demo.py
