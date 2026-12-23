import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import MaxNLocator


class LibraryDashboard:
    """Manages, validates, analyzes, and visualizes E-Library borrowing data."""

    def __init__(self):
        self.df = None
        
        self.required_columns = [
            "Transaction ID",
            "Date",
            "User ID",
            "Book Title",
            "Genre",
            "Borrowing Duration (Days)",
        ]

    def load_data(self, file_path):
        """Load, validate, and clean the CSV dataset using loops, conditionals, and Pandas."""
        file_path = file_path.strip().strip('"').strip("'")

        
        if not file_path.lower().endswith(".csv"):
            print("Error: Invalid file format. Please provide a .csv file.")
            return False

        if not os.path.isfile(file_path):
            print(f"Error: File '{file_path}' not found.")
            return False

        
        try:
            raw_df = pd.read_csv(file_path)
        except pd.errors.EmptyDataError:
            print("Error: The CSV file is empty.")
            return False
        except Exception as err:
            print(f"Error reading CSV file: {err}")
            return False

        raw_df.columns = raw_df.columns.str.strip()

        
        missing_cols = []
        for col in self.required_columns:
            if col not in raw_df.columns:
                missing_cols.append(col)

        if missing_cols:
            print(f"Error: Missing required columns: {missing_cols}")
            return False

        
        before_dupes = len(raw_df)
        df = raw_df.drop_duplicates().copy()
        removed_dupes = before_dupes - len(df)
        if removed_dupes > 0:
            print(f"[Cleaning] Removed {removed_dupes} duplicate row(s).")

        
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        df["Borrowing Duration (Days)"] = pd.to_numeric(
            df["Borrowing Duration (Days)"], errors="coerce"
        )

        
        missing_duration_rows = 0
        invalid_duration_rows = 0
        missing_genre_rows = 0
        invalid_core_rows = 0

        for idx, row in df.iterrows():
            if (
                pd.isna(row["Transaction ID"])
                or pd.isna(row["Date"])
                or pd.isna(row["User ID"])
                or pd.isna(row["Book Title"])
            ):
                invalid_core_rows += 1
                print(f"[Warning] Row (idx + 2): Missing/invalid core field (will drop).")
            elif pd.isna(row["Borrowing Duration (Days)"]):
                missing_duration_rows += 1
                print(f"[Warning] Row {idx + 2}: Missing borrowing duration (will fill with median).")
            elif row["Borrowing Duration (Days)"] <= 0:
                invalid_duration_rows += 1
                print(f"[Warning] Row {idx + 2}: Invalid duration {row['Borrowing Duration (Days)']} (will drop).")

            if pd.isna(row["Genre"]):
                missing_genre_rows += 1

       
        df = df.dropna(subset=["Transaction ID", "Date", "User ID", "Book Title"])
        df = df[
            df["Borrowing Duration (Days)"].isna()
            | (df["Borrowing Duration (Days)"] > 0)
        ].copy()

        if df.empty or not df("Borrowing Duration (Days)").notna().any():
            print("Error: No valid records remain after cleaning.")
            return False

        
        df["Genre"] = df["Genre"].fillna("Unknown")
        median_duration = float(
            np.nanmedian(df["Borrowing Duration (Days)"].to_numpy(dtype=float))
        )
        df["Borrowing Duration (Days)"] = df["Borrowing Duration (Days)"].fillna(
            median_duration
        )

        
        df["Month"] = df["Date"].dt.to_period("M").astype(str)
        df["Day of Week"] = df["Date"].dt.day_name()
        df["Late Return"] = np.where(df["Borrowing Duration (Days)"] > 14, "Yes", "No")

        user_counts = df.groupby("User ID")["Transaction ID"].transform("count")
        df["Borrower Type"] = np.where(user_counts >= 3, "Frequent", "Regular")

       
        if "Time" in df.columns:
            hours = pd.to_datetime(df["Time"], format="%H:%M", errors="coerce").dt.hour
            conditions = [
                (hours >= 8) & (hours < 12),
                (hours >= 12) & (hours < 16),
                (hours >= 16) & (hours <= 20),
            ]
            labels = ["Morning (8-12)", "Afternoon (12-16)", "Evening (16-20)"]
            df["Time Slot"] = np.select(conditions, labels, default="Other")

        self.df = df.sort_values("Date").reset_index(drop=True)

        print(
            f"\nDataset loaded successfully! Valid records: {len(self.df)} "
            f"(Dropped core invalid: {invalid_core_rows}, "
            f"Dropped bad duration: {invalid_duration_rows}, 
            f"Filled duration: {missing_duration_rows}, 
            f"Filled genre: {missing_genre_rows}).
        )
        return True

    def calculate_statistics(self, data=None, display=True):
        "Calculate borrowing statistics using NumPy arrays and Pandas aggregations."
        target_df = self.df if data is None else data
        if target_df is None or target_df.empty:
            print("No data available for statistics.")
            return None

        
        durations = target_df["Borrowing Duration (Days)"].to_numpy(dtype=float)
        avg_duration = round(float(np.mean(durations)), 2)
        median_duration = round(float(np.median(durations)), 2)
        std_duration = round(float(np.std(durations)), 2)
        min_duration = round(float(np.min(durations)), 2)
        max_duration = round(float(np.max(durations)), 2)

        
        book_counts = target_df["Book Title"].value_counts()
        most_borrowed_book = book_counts.idxmax()
        most_borrowed_count = int(book_counts.max())

        day_counts = target_df["Day of Week"].value_counts()
        busiest_day = day_counts.idxmax()
        busiest_day_count = int(day_counts.max())

        late_returns = int((target_df["Late Return"] == "Yes").sum())

        genre_summary = (
            target_df.groupby("Genre")
            .agg(
                Total_Borrowings=("Transaction ID", "count"),
                Avg_Duration=("Borrowing Duration (Days)", "mean"),
            )
            .round(2)
        )

        
        user_col = "User Type" if "User Type" in target_df.columns else "Borrower Type"
        user_summary = (
            target_df.groupby(user_col)
            .agg(
                Total_Borrowings=("Transaction ID", "count"),
                Avg_Duration=("Borrowing Duration (Days)", "mean"),
            )
            .round(2)
        )

        stats = {
            "total_transactions": len(target_df),
            "most_borrowed_book": most_borrowed_book,
            "most_borrowed_count": most_borrowed_count,
            "busiest_day": busiest_day,
            "busiest_day_count": busiest_day_count,
            "avg_duration": avg_duration,
            "median_duration": median_duration,
            "std_duration": std_duration,
            "min_duration": min_duration,
            "max_duration": max_duration,
            "late_returns": late_returns,
            "genre_summary": genre_summary,
            "user_col": user_col,
            "user_summary": user_summary,
            "top_5_books": book_counts.head(5),
        }

        if display:
            print("\n===== E-LIBRARY STATISTICS =====")
            print(f"Total Transactions        : {stats['total_transactions']}")
            print(f"Most Borrowed Book        : {most_borrowed_book} ({most_borrowed_count} times)")
            print(f"Busiest Day               : {busiest_day} ({busiest_day_count} borrowings)")
            print(f"Average Duration (Days)   : {avg_duration}")
            print(f"Median Duration (Days)    : {median_duration}")
            print(f"Std Dev Duration (Days)   : {std_duration}")
            print(f"Min / Max Duration (Days) : {min_duration} / {max_duration}")
            print(f"Late Returns (> 14 days)  : {late_returns}")
            print("\n--- Breakdown by Genre ---")
            print(genre_summary.to_string())
            print(f"\n--- Breakdown by {user_col} ---")
            print(user_summary.to_string())

        return stats

    def filter_transactions(self, condition):
        """
        Filter transactions using a dictionary of optional criteria:
        genre, start_date, end_date, min_days, max_days.
        """
        if self.df is None or self.df.empty:
            print("Please load a dataset first.")
            return None

        filtered = self.df.copy()

        try:
            if condition.get("genre"):
                genre_val = condition["genre"].strip().lower()
                filtered = filtered[filtered["Genre"].str.lower() == genre_val]

            if condition.get("start_date"):
                start = pd.to_datetime(condition["start_date"])
                filtered = filtered[filtered["Date"] >= start]

            if condition.get("end_date"):
                end = pd.to_datetime(condition["end_date"])
                filtered = filtered[filtered["Date"] <= end]

            if condition.get("min_days") is not None:
                filtered = filtered[
                    filtered["Borrowing Duration (Days)"] >= float(condition["min_days"])
                ]

            if condition.get("max_days") is not None:
                filtered = filtered[
                    filtered["Borrowing Duration (Days)"] <= float(condition["max_days"])
                ]
        except ValueError:
            print("Error: Invalid filter format. Check dates (YYYY-MM-DD) or numbers.")
            return None

        print(f"\nFilter applied: {len(filtered)} matching record(s) found.")
        return filtered

    def generate_report(self, data=None, save_path="library_report.txt"):
        """Generate a formatted summary report and save it to a text file."""
        stats = self.calculate_statistics(data=data, display=False)
        if stats is None:
            return None

        lines = [
            "========================================",
            "   E-LIBRARY DATA INSIGHTS REPORT",
            "========================================",
            f"Total Transactions        : {stats['total_transactions']}",
            f"Most Borrowed Book        : {stats['most_borrowed_book']} ({stats['most_borrowed_count']} borrows)",
            f"Busiest Day               : {stats['busiest_day']} ({stats['busiest_day_count']} borrows)",
            f"Late Returns (> 14 days)  : {stats['late_returns']}",
            "",
            "--- Borrowing Duration Stats (NumPy) ---",
            f"Average : {stats['avg_duration']} days",
            f"Median  : {stats['median_duration']} days",
            f"Std Dev : {stats['std_duration']} days",
            f"Range   : {stats['min_duration']} to {stats['max_duration']} days",
            "",
            "--- Top 5 Most Borrowed Books ---",
            stats["top_5_books"].to_string(),
            "",
            "--- Summary by Genre ---",
            stats["genre_summary"].to_string(),
            "",
            "--- Summary by {stats['user_col']} ---",
            stats["user_summary"].to_string(),
            "========================================",
        ]
        report = "\n".join(lines)
        print("\n" + report)

        with open(save_path, "w", encoding="utf-8") as f:
            f.write(report)
        print(f"\nReport saved to '{save_path}'.")
        return report

    def visualize_data(self, data=None, save_path="library_dashboard.png"):
        """Display and save Bar, Line, Pie, and Heatmap charts in one 2x2 dashboard."""
        target_df = self.df if data is None else data
        if target_df is None or target_df.empty:
            print("No data available to visualize.")
            return

        sns.set_theme(style="whitegrid")
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        fig.suptitle("E-Library Data Insights Dashboard", fontsize=16, fontweight="bold")

        
        top_books = target_df["Book Title"].value_counts().head(5)
        sns.barplot(
            x=top_books.values,
            y=top_books.index,
            color="#4C72B0",
            label="Borrow Count",
            ax=axes[0, 0],
        )
        axes[0, 0].set_title("Top 5 Most Borrowed Books")
        axes[0, 0].set_xlabel("Number of Borrowings")
        axes[0, 0].set_ylabel("Book Title")
        axes[0, 0].xaxis.set_major_locator(MaxNLocator(integer=True))
        axes[0, 0].legend(loc="lower right")

       
        monthly_counts = target_df.groupby("Month")["Transaction ID"].count().sort_index()
        axes[0, 1].plot(
            monthly_counts.index,
            monthly_counts.values,
            marker="o",
            linewidth=2,
            color="#2CA02C",
            label="Total Borrowings",
        )
        axes[0, 1].set_title("Borrowing Trends Over Months")
        axes[0, 1].set_xlabel("Month")
        axes[0, 1].set_ylabel("Number of Borrowings")
        axes[0, 1].yaxis.set_major_locator(MaxNLocator(integer=True))
        axes[0, 1].tick_params(axis="x", rotation=30)
        axes[0, 1].legend()

        
        genre_counts = target_df["Genre"].value_counts()
        wedges, _, _ = axes[1, 0].pie(
            genre_counts.values,
            autopct="%1.1f%",
            startangle=140,
            colors=sns.color_palette("pastel"),
        )
        axes[1, 0].set_title("Distribution of Books Borrowed by Genre")
        axes[1, 0].legend(
            wedges,
            genre_counts.index,
            title="Genre",
            loc="lower center",
            bbox_to_anchor=(0.5, -0.18),
            ncol=3,
        )

        
        day_order = [
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday",
            "Saturday",
            "Sunday",
        ]
        if "Time Slot" in target_df.columns:
            slot_order = ["Morning (8-12)", "Afternoon (12-16)", "Evening (16-20)"]
            if "Other" in target_df["Time Slot"].values:
                slot_order.append("Other")
            heatmap_data = pd.crosstab(target_df["Day of Week"], target_df["Time Slot"])
            heatmap_data = heatmap_data.reindex(
                index=day_order, columns=slot_order, fill_value=0
            )
            x_label = "Time of Day"
            chart_title = "Borrowing Activity by Day and Time"
        else:
            heatmap_data = pd.crosstab(target_df["Day of Week"], target_df["Month"])
            heatmap_data = heatmap_data.reindex(index=day_order, fill_value=0)
            x_label = "Month"
            chart_title = "Borrowing Activity by Day and Month"

        sns.heatmap(
            heatmap_data,
            annot=True,
            fmt="d",
            cmap="YlGnBu",
            linewidths=0.5,
            cbar_kws={"label": "Number of Borrowings"},
            ax=axes[1, 1],
        )
        axes[1, 1].set_title(chart_title)
        axes[1, 1].set_xlabel(x_label)
        axes[1, 1].set_ylabel("Day of Week")
        axes[1, 1].tick_params(axis="x", rotation=15)

        plt.tight_layout(rect=[0, 0.04, 1, 0.95])
        plt.savefig(save_path, dpi=150, bbox_inches="tight")
        print(f"Dashboard image saved to '{save_path}'.")
        plt.show()


def main():
    dashboard = LibraryDashboard()
    print("=== E-Library Data Insights Dashboard ===")

    while True:
        path = input(
            "\nEnter CSV file path (press Enter for 'library_transactions.csv', or type 'exit'): "
        ).strip()
        if path.lower() == "exit":
            return
        if path == "":
            path = "library_transactions.csv"
        if dashboard.load_data(path):
            break

    while True:
        print("\n--- Menu ---")
        print("1. Show Statistics (NumPy & Pandas)")
        print("2. Filter Transactions")
        print("3. Generate Summary Report")
        print("4. Show Visualizations (Dashboard)")
        print("5. Preview Cleaned Dataset")
        print("6. Load a Different CSV File")
        print("7. Exit")

        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            dashboard.calculate_statistics()

        elif choice == "2":
            print("\nLeave any filter blank to skip it.")
            genre = input("Genre (e.g., Technology, Fiction): ").strip()
            start_date = input("Start Date (YYYY-MM-DD): ").strip()
            end_date = input("End Date (YYYY-MM-DD): ").strip()
            min_days_raw = input("Minimum Borrowing Days: ").strip()
            max_days_raw = input("Maximum Borrowing Days: ").strip()

            try:
                condition = {
                    "genre": genre or None,
                    "start_date": start_date or None,
                    "end_date": end_date or None,
                    "min_days": float(min_days_raw) if min_days_raw else None,
                    "max_days": float(max_days_raw) if max_days_raw else None,
                }
            except ValueError:
                print("Error: Borrowing days must be a number.")
                continue

            filtered_df = dashboard.filter_transactions(condition)
            if filtered_df is not None and not filtered_df.empty:
                print(filtered_df.to_string(index=False))
                if input("\nShow statistics for filtered data? (y/n): ").strip().lower() == "y":
                    dashboard.calculate_statistics(data=filtered_df)

        elif choice == "3":
            dashboard.generate_report()

        elif choice == "4":
            dashboard.visualize_data()

        elif choice == "5":
            print("\n--- First 10 Cleaned Rows ---")
            print(dashboard.df.head(10).to_string(index=False))

        elif choice == "6":
            new_path = input("Enter new CSV file path: ").strip()
            dashboard.load_data(new_path)

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
