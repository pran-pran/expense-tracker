# 💰 Personal Expense Tracker

A simple, interactive expense tracking app built with **Streamlit** and **Python**.  
It allows you to log daily expenses, view monthly breakdowns, set budget alerts, and export your data — all without needing a database.

## 🚀 Features
- **Add Expenses**: Log date, category, and amount.
- **Monthly Breakdown**: Filter expenses by month.
- **Visual Reports**: Bar & pie charts for category-wise spending.
- **Budget Alerts**: Get notified when you exceed your monthly budget.
- **Export Data**: Download monthly expense data as CSV.
- **CSV Storage**: No database needed — expenses are saved locally.

## 🛠 Tech Stack
- [Python](https://www.python.org/)
- [Streamlit](https://streamlit.io/)
- [Pandas](https://pandas.pydata.org/)
- [Matplotlib](https://matplotlib.org/)

## 📦 Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/expense_tracker.git
   cd expense_tracker
2. Install Dependencies:
   ```bash
   pip install -r requirements.txt
3. Run the app locally:
   ```bash
   streamlit run app.py
4. The app will open in your browser at:
   ```bash
   http://localhost:8501

## 🌐 Deployment
This app can be deployed for free on Streamlit Community Cloud.

Steps:
- Push your code to a GitHub repository.
- Go to Streamlit Cloud, log in with GitHub.
- Create a new app:
- Repo: your GitHub repo
- Branch: main
- Main file path: app.py
- Click Deploy.

## 📁 Project Structure
expense_tracker/

│── app.py              
│── expenses.csv        
│── requirements.txt    
│── README.md           

### 📌 Notes
On Streamlit Cloud, changes to expenses.csv may reset after app restarts.
For persistent cloud storage, integrate Google Sheets or a cloud database.

## 📜 License
This project is open-source and available under the MIT License.





