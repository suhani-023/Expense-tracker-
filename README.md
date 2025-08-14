💰 Personal Expense Tracker

A simple and interactive **web application** built with **Python, Streamlit, MySQL, Pandas, and Matplotlib** to record, store, and analyze personal expenses.  
The app provides **category-wise summaries**, **monthly spending trends**, and **visual charts** for better financial insights.

🚀 Features
- Add new expenses with date, category, description, and amount.
- Store expenses securely in a **MySQL database**.
- View all past expenses in a sortable table.
- **Category-wise spending analysis** with bar charts.
- **Monthly spending trends** with line graphs.
- User-friendly **Streamlit UI**.

🛠 Tech Stack
- **Python** (Core logic)
- **Streamlit** (Web UI)
- **MySQL** (Database)
- **Pandas & NumPy** (Data analysis)
- **Matplotlib** (Data visualization)

📂 Project Structure
expense-tracker/
│── expense_tracker.py # Main application
│── requirements.txt # Python dependencies
│── sample_data/
│ └── expenses.sql # Sample MySQL database data
│── README.md # Project documentation

📦 Installation & Setup

1️⃣ Clone the Repository
```bash
git clone https://github.com/suhani-023/expense-tracker.git
cd expense-tracker

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ MySQL Database Setup
Open MySQL and create the database:
CREATE DATABASE expense_tracker;
USE expense_tracker;

CREATE TABLE expenses (
    id INT PRIMARY KEY AUTO_INCREMENT,
    date DATE,
    category VARCHAR(50),
    description VARCHAR(255),
    amount FLOAT
);

(Optional) Import sample data:
mysql -u root -p expense_tracker < sample_data/expenses.sql

4️⃣ Run the App
streamlit run expense_tracker.py

👤 Author

Suhani singh

GitHub: @suhani-023

LinkedIn: 




