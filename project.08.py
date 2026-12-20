import numpy as np


class DataAnalytics:
    def __init__(self, array=None):
        self.__array = array

    def get_array(self):
        return self.__array

    def __has_array(self):
        if self.__array is None:
            print("\n[!] Please create an array first (Option 1).")
            return False
        return True

    @staticmethod
    def input_elements(count, prompt_text="Enter elements separated by space: "):
        while True:
            try:
                raw = input(prompt_text)
                nums = list(map(float, raw.split()))
                if len(nums) != count:
                    print(f"[!] Please enter exactly {count} numbers.")
                    continue
                return nums
            except ValueError:
                print("[!] Invalid input. Please enter numbers only.")

    @classmethod
    def from_list(cls, data_list, shape=None):
        arr = np.array(data_list)
        if shape:
            arr = arr.reshape(shape)
        return cls(arr)

    def create_array(self):
        print("\nSelect the type of array to create:")
        print("1. 1D Array")
        print("2. 2D Array")
        print("3. 3D Array")
        choice = input("Enter your choice: ")

        if choice == "1":
            n = int(input("Enter the number of elements: "))
            elems = self.input_elements(n, f"Enter {n} elements separated by space: ")
            self.__array = np.array(elems)

        elif choice == "2":
            rows = int(input("Enter the number of rows: "))
            cols = int(input("Enter the number of columns: "))
            total = rows * cols
            elems = self.input_elements(total, f"Enter {total} elements separated by space: ")
            self.__array = np.array(elems).reshape(rows, cols)

        elif choice == "3":
            depth = int(input("Enter depth (number of 2D blocks): "))
            rows = int(input("Enter the number of rows: "))
            cols = int(input("Enter the number of columns: "))
            total = depth * rows * cols
            elems = self.input_elements(total, f"Enter {total} elements separated by space: ")
            self.__array = np.array(elems).reshape(depth, rows, cols)

        else:
            print("[!] Invalid choice.")
            return

        print("\nArray created successfully:")
        print(self.__array)
        self.indexing_slicing_menu()

    def indexing_slicing_menu(self):
        while True:
            print("\nChoose an operation:")
            print("1. Indexing")
            print("2. Slicing")
            print("3. Go Back")
            choice = input("Enter your choice: ")

            if choice == "1":
                idx_str = input("Enter index (for 2D use row,col e.g. 0,1): ")
                idx = tuple(map(int, idx_str.split(",")))
                try:
                    print("Element at index:", self.__array[idx])
                except IndexError:
                    print("[!] Index out of range.")

            elif choice == "2":
                try:
                    if self.__array.ndim == 1:
                        s = input("Enter range (start:end): ")
                        start, end = map(int, s.split(":"))
                        print("\nSliced Array:\n", self.__array[start:end])
                    elif self.__array.ndim == 2:
                        r = input("Enter the row range (start:end): ")
                        c = input("Enter the column range (start:end): ")
                        r1, r2 = map(int, r.split(":"))
                        c1, c2 = map(int, c.split(":"))
                        print("\nSliced Array:\n", self.__array[r1:r2, c1:c2])
                    else:
                        print("Slicing for 3D array (enter start:end for each axis):")
                        d1, d2 = map(int, input("Depth range (start:end): ").split(":"))
                        r1, r2 = map(int, input("Row range (start:end): ").split(":"))
                        c1, c2 = map(int, input("Column range (start:end): ").split(":"))
                        print("\nSliced Array:\n", self.__array[d1:d2, r1:r2, c1:c2])
                except ValueError:
                    print("[!] Please use the format start:end (e.g. 0:2).")

            elif choice == "3":
                break
            else:
                print("[!] Invalid choice.")

    def math_operations(self):
        if not self.__has_array():
            return

        print("\nChoose a mathematical operation:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication (Element-wise)")
        print("4. Division")
        print("5. Dot Product / Matrix Multiplication (2D)")
        choice = input("Enter your choice: ")

        if choice in ("1", "2", "3", "4"):
            total = self.__array.size
            elems = self.input_elements(
                total, f"Enter the same-size array elements ({total} elements separated by space): "
            )
            arr2 = np.array(elems).reshape(self.__array.shape)

            print("\nOriginal Array:\n", self.__array)
            print("\nSecond Array:\n", arr2)

            if choice == "1":
                print("\nResult of Addition:\n", self.__array + arr2)
            elif choice == "2":
                print("\nResult of Subtraction:\n", self.__array - arr2)
            elif choice == "3":
                print("\nResult of Multiplication:\n", self.__array * arr2)
            elif choice == "4":
                with np.errstate(divide="ignore", invalid="ignore"):
                    print("\nResult of Division:\n", np.divide(self.__array, arr2))

        elif choice == "5":
            if self.__array.ndim != 2:
                print("[!] Matrix multiplication requires a 2D array.")
                return
            r = int(input("Enter rows for second matrix: "))
            c = int(input("Enter columns for second matrix: "))
            if self.__array.shape[1] != r:
                print(f"[!] Columns of first ({self.__array.shape[1]}) must equal rows of second ({r}).")
                return
            elems = self.input_elements(r * c, f"Enter {r * c} elements separated by space: ")
            arr2 = np.array(elems).reshape(r, c)
            print("\nDot Product / Matrix Multiplication:\n", np.matmul(self.__array, arr2))

        else:
            print("[!] Invalid choice.")

    def combine_or_split(self):
        if not self.__has_array():
            return

        print("\nCombine or Split Arrays:")
        print("1. Combine Arrays (Vertical Stack)")
        print("2. Split Array")
        choice = input("Enter your choice: ")

        if choice == "1":
            total = self.__array.size
            elems = self.input_elements(
                total, f"Enter the elements of another array to combine ({total} elements separated by space): "
            )
            arr2 = np.array(elems).reshape(self.__array.shape)
            combined = np.vstack((self.__array, arr2))
            print("\nOriginal Array:\n", self.__array)
            print("\nSecond Array:\n", arr2)
            print("\nCombined Array (Vertical Stack):\n", combined)

        elif choice == "2":
            parts = int(input("Enter number of equal parts to split into: "))
            try:
                split_arr = np.array_split(self.__array, parts)
                print("\nSplit Arrays:")
                for i, part in enumerate(split_arr, 1):
                    print(f"Part {i}:\n{part}")
            except Exception as e:
                print("[!] Could not split array:", e)
        else:
            print("[!] Invalid choice.")

    def search_sort_filter(self):
        if not self.__has_array():
            return

        print("\nSearch, Sort, and Filter:")
        print("1. Search a value")
        print("2. Sort the array")
        print("3. Filter values")
        choice = input("Enter your choice: ")

        if choice == "1":
            val = float(input("Enter value to search: "))
            positions = np.where(self.__array == val)
            if len(positions[0]) > 0:
                coords = list(zip(*positions))
                print(f"Value {val} found at index/indices: {coords}")
            else:
                print(f"Value {val} not found in the array.")

        elif choice == "2":
            order = input("Sort in Ascending (a) or Descending (d)? ").lower()
            sorted_arr = np.sort(self.__array)
            if order == "d":
                sorted_arr = np.flip(sorted_arr, axis=-1)
            print("\nOriginal Array:\n", self.__array)
            print("\nSorted Array:\n", sorted_arr)
            print("(Sorting applied row-wise.)")

        elif choice == "3":
            op = input("Choose condition (>, <, ==): ")
            val = float(input("Enter value to compare against: "))
            if op == ">":
                filtered = self.__array[self.__array > val]
            elif op == "<":
                filtered = self.__array[self.__array < val]
            elif op == "==":
                filtered = self.__array[self.__array == val]
            else:
                print("[!] Invalid operator.")
                return
            print("\nFiltered Values:\n", filtered)
        else:
            print("[!] Invalid choice.")

    def aggregates_and_stats(self):
        if not self.__has_array():
            return

        print("\nChoose an aggregate/statistical operation:")
        print("1. Sum")
        print("2. Mean")
        print("3. Median")
        print("4. Standard Deviation")
        print("5. Variance")
        print("6. Minimum & Maximum")
        print("7. Percentile")
        print("8. Correlation Coefficient (with another array)")
        choice = input("Enter your choice: ")

        print("\nOriginal Array:\n", self.__array)

        if choice == "1":
            print("\nSum of Array:", np.sum(self.__array))
        elif choice == "2":
            print("\nMean of Array:", np.mean(self.__array))
        elif choice == "3":
            print("\nMedian of Array:", np.median(self.__array))
        elif choice == "4":
            print("\nStandard Deviation of Array:", np.std(self.__array))
        elif choice == "5":
            print("\nVariance of Array:", np.var(self.__array))
        elif choice == "6":
            print("\nMinimum:", np.min(self.__array))
            print("Maximum:", np.max(self.__array))
        elif choice == "7":
            p = float(input("Enter percentile (0-100): "))
            print(f"\n{p}th Percentile:", np.percentile(self.__array, p))
        elif choice == "8":
            total = self.__array.size
            elems = self.input_elements(
                total, f"Enter {total} elements for the second array: "
            )
            corr = np.corrcoef(self.__array.flatten(), np.array(elems))
            print("\nCorrelation Coefficient Matrix:\n", corr)
        else:
            print("[!] Invalid choice.")


def main():
    analyzer = DataAnalytics()

    print("Welcome to the NumPy Analyzer!")
    print("=" * 35)

    while True:
        print("\nChoose an option:")
        print("1. Create a Numpy Array")
        print("2. Perform Mathematical Operations")
        print("3. Combine or Split Arrays")
        print("4. Search, Sort, or Filter Arrays")
        print("5. Compute Aggregates and Statistics")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            analyzer.create_array()
        elif choice == "2":
            analyzer.math_operations()
        elif choice == "3":
            analyzer.combine_or_split()
        elif choice == "4":
            analyzer.search_sort_filter()
        elif choice == "5":
            analyzer.aggregates_and_stats()
        elif choice == "6":
            print("\nThank you for using the NumPy Analyzer! Goodbye!")
            break
        else:
            print("[!] Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
