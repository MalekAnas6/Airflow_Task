# Airflow DEPI Task

This project contains a simple Apache Airflow DAG task.  
The DAG demonstrates basic usage of **BashOperator** and **PythonOperator**.

---

## 📂 DAG Overview

The DAG is named **`airflow_depi_task`** and contains 3 tasks:

1. **Print Current Date**  
   Uses `BashOperator` to print the system date.

2. **Print Welcome Message**  
   Uses `PythonOperator` to print a welcome message with my name.

3. **Generate Random Number**  
   Uses `PythonOperator` to generate a random number between 1 and 1000 and save it to `/tmp/random.txt`.

---

## ⚙️ Task Order

The tasks run in the following order:

print_date → welcome_message → random_number

---

## 📸 Screenshots

### DAG Graph View
![DAG Graph](screenshots/graph.png)

### Task Logs
![Task Logs](screenshots/log1.png)
![Task Logs](screenshots/log2.png)
![Task Logs](screenshots/log3.png)

---

## 📝 Notes

- DAG ran successfully, all tasks completed without errors.  
- Random number file was generated at `/tmp/random.txt`.  
- Airflow version used: **2.9.0** (adjust this if you used a different version).  

---

## 🚀 How to Run

1. Place the DAG file (`airflow_task.py`) inside your Airflow `dags/` folder.  
2. Start Airflow scheduler & webserver (if using Docker Compose):  
   ```bash
   docker-compose up