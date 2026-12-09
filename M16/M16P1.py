# Module 16 - Weighted exam score, based on Module 4 Problem 1.
from tkinter import Tk, StringVar, ttk
from math import isfinite


# Apply the original weights to the two exam scores.
def weighted_score(first_score, second_score):
    return first_score * 0.60 + second_score * 0.40


# Build the input window and connect the Calculate button to the score calculation.
def main():
    window = Tk()
    window.title("Weighted Exam Score - Problem 1")
    panel = ttk.Frame(window, padding=16)
    panel.grid(sticky="nsew")

    ttk.Label(panel, text="First exam score (60%)").grid(row=0, column=0, sticky="w")
    first_entry = ttk.Entry(panel, width=16)
    first_entry.grid(row=0, column=1, padx=8, pady=4)

    ttk.Label(panel, text="Second exam score (40%)").grid(row=1, column=0, sticky="w")
    second_entry = ttk.Entry(panel, width=16)
    second_entry.grid(row=1, column=1, padx=8, pady=4)

    result = StringVar(value="")
    status = StringVar(value="")

    # Read both entries and show the calculated score or an input error.
    def calculate():
        result.set("")
        status.set("")
        try:
            first_score = float(first_entry.get())
            second_score = float(second_entry.get())
            if not isfinite(first_score) or not isfinite(second_score):
                raise ValueError
        except ValueError:
            status.set("Enter a valid number for each exam score.")
            return

        total = weighted_score(first_score, second_score)
        result.set(f"Total score: {total:.2f}")

    ttk.Button(panel, text="Calculate", command=calculate).grid(
        row=2, column=0, columnspan=2, pady=8
    )
    ttk.Label(panel, textvariable=result).grid(row=3, column=0, columnspan=2)
    ttk.Label(panel, textvariable=status).grid(row=4, column=0, columnspan=2)
    first_entry.focus_set()
    window.mainloop()


if __name__ == "__main__":
    main()
