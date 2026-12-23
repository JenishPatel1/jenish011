Respected ,zeeeshan sir


​I have made a Python project called E-Library Data Insights Dashboard. It reads library borrowing data, checks for errors, cleans it, analyzes it, and shows graphs. I used OOP, NumPy, Pandas, Matplotlib, and Seaborn in this project.
​What the project does:
​Input and Validation: It takes .csv files, checks if any columns are missing, removes duplicate rows, catches wrong entries using loops and if-else conditions, and fills missing durations using the median.
​OOP Structure: All the features are put inside one class called LibraryDashboard (load_data, calculate_statistics, filter_transactions, generate_report, visualize_data).
​Analytics (NumPy & Pandas): It finds the mean, median, standerd deviation, and min/max borrowing duration. It also finds the most borrowed book, the busiest day, late returns , borrower frequency (Frequent vs. Regular), and groups data by genre and user type.
​Filtering and Reports: You can filter the data by genre, date range, and borrowing duration. It prints the report and also saves it in library_report.txt.
​Charts: It shows and saves library_dashboard.png with 4 graphs:
​1. Bar Chart – Top 5 most borrowed books
​2. Line Graph – Borrowing trends over months
​3. Pie Chart – Books borrowed by genre
​4. Heatmap – Borrowing activity by day and time if Time is not there, it uses day and month instead
​Files in the folder:
​library_dashboard.py – Main Python file
​library_transactions.csv – Sample data for testing there is 3 extra dirty rows added on purpose to show validation
​

thank you 