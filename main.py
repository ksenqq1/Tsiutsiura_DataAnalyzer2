
import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import random


class DataAnalyzer:

    def __init__(self, root):
        self.root = root
        self.compact_layout = self.root.winfo_screenheight() < 900
        self.root.title("Data Analyzer")
        self.root.geometry("1150x900")
        self.root.minsize(950, 750)
        self.root.configure(bg="#11131c")

        self.bg = "#11131c"
        self.panel = "#1c2030"
        self.accent = "#8b7cff"
        self.white = "#f1f2fa"
        self.muted = "#a0a5ba"
        self.green = "#59d6a5"

        self.values = []
        self.results = []
        self.figure = None
        self.ax = None
        self.canvas = None

        self.setup_style()
        self.create_interface()
        # Build the Matplotlib canvas after Tk has mapped and laid out its frame.
        self.root.after(100, self.generate_data)

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background=self.panel,
            foreground=self.white,
            fieldbackground=self.panel,
            rowheight=27
        )

        style.configure(
            "Treeview.Heading",
            background="#30354a",
            foreground=self.white,
            font=("Segoe UI", 10, "bold")
        )

    def create_interface(self):

        header = tk.Frame(self.root, bg=self.bg)
        header.pack(fill="x", padx=25, pady=4 if self.compact_layout else 20)

        tk.Label(
            header,
            text="DATA ANALYZER",
            font=("Segoe UI", 25, "bold"),
            bg=self.bg,
            fg=self.white
        ).pack(side="left")

        tk.Label(
            header,
            text="PYTHON APPLICATION",
            font=("Segoe UI", 9),
            bg=self.bg,
            fg=self.muted
        ).pack(side="right", pady=15)

        # Calculator

        calculator = tk.Frame(
            self.root,
            bg=self.panel,
            padx=20,
            pady=4 if self.compact_layout else 15
        )
        calculator.pack(fill="x", padx=25, pady=2 if self.compact_layout else 8)

        tk.Label(
            calculator,
            text="MATHEMATICAL CALCULATOR",
            font=("Segoe UI", 12, "bold"),
            bg=self.panel,
            fg=self.white
        ).pack(anchor="w")

        tk.Label(
            calculator,
            text="Formula: f(x) = xВІ + 2x + 5",
            font=("Segoe UI", 11),
            bg=self.panel,
            fg=self.accent
        ).pack(anchor="w", pady=0 if self.compact_layout else 5)

        input_row = tk.Frame(calculator, bg=self.panel)
        input_row.pack(fill="x", pady=1 if self.compact_layout else 8)

        self.input_entry = tk.Entry(
            input_row,
            font=("Segoe UI", 12),
            bg="#292e42",
            fg=self.white,
            insertbackground=self.white,
            relief="flat"
        )
        self.input_entry.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=3 if self.compact_layout else 9,
            padx=(0, 12)
        )

        tk.Button(
            input_row,
            text="CALCULATE",
            command=self.calculate_input,
            bg=self.accent,
            fg="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=20,
            pady=9
        ).pack(side="left")

        self.result_label = tk.Label(
            calculator,
            text="Result: -",
            font=("Segoe UI", 12, "bold"),
            bg=self.panel,
            fg=self.green
        )
        self.result_label.pack(anchor="w", pady=0 if self.compact_layout else 5)

        # Statistics

        stats_frame = tk.Frame(self.root, bg=self.bg)
        stats_frame.pack(fill="x", padx=25, pady=2 if self.compact_layout else 10)

        self.stat_labels = {}

        for title in ["COUNT", "AVERAGE", "MINIMUM", "MAXIMUM"]:

            card = tk.Frame(
                stats_frame,
                bg=self.panel,
                padx=15,
                pady=4 if self.compact_layout else 12
            )
            card.pack(
                side="left",
                fill="both",
                expand=True,
                padx=5
            )

            tk.Label(
                card,
                text=title,
                font=("Segoe UI", 9, "bold"),
                bg=self.panel,
                fg=self.muted
            ).pack()

            value = tk.Label(
                card,
                text="-",
                font=("Segoe UI", 18, "bold"),
                bg=self.panel,
                fg=self.white
            )
            value.pack(pady=0 if self.compact_layout else 5)

            self.stat_labels[title] = value

        # Buttons

        buttons = tk.Frame(self.root, bg=self.bg)
        buttons.pack(fill="x", padx=30, pady=1 if self.compact_layout else 8)

        tk.Button(
            buttons,
            text="GENERATE NEW DATA",
            command=self.generate_data,
            bg=self.accent,
            fg="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=15,
            pady=8
        ).pack(side="left", padx=5)

        tk.Button(
            buttons,
            text="SORT VALUES",
            command=self.sort_values,
            bg="#287c67",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=15,
            pady=8
        ).pack(side="left", padx=5)

        # Table

        table_frame = tk.Frame(
            self.root,
            bg=self.panel
        )
        table_frame.pack(
            fill="x",
            padx=30,
            pady=1 if self.compact_layout else 10
        )

        tk.Label(
            table_frame,
            text="DATA TABLE",
            font=("Segoe UI", 12, "bold"),
            bg=self.panel,
            fg=self.white
        ).pack(anchor="w", padx=12, pady=2 if self.compact_layout else 10)

        columns = ("number", "original", "calculated")

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=2 if self.compact_layout else 5
        )

        self.table.heading("number", text="ID")
        self.table.heading("original", text="Original value")
        self.table.heading("calculated", text="Calculated value")

        self.table.column("number", width=70, anchor="center")
        self.table.column("original", width=180, anchor="center")
        self.table.column("calculated", width=180, anchor="center")

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        self.table.configure(yscrollcommand=scrollbar.set)

        self.table.pack(
            side="left",
            fill="x",
            expand=True,
            padx=10,
            pady=5
        )

        scrollbar.pack(side="right", fill="y")

        # GRAPH - separate large section

        graph_container = tk.Frame(
            self.root,
            bg=self.panel,
            padx=10,
            pady=10
        )

        graph_container.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=2 if self.compact_layout else 10
        )

        tk.Label(
            graph_container,
            text="DATA VISUALIZATION",
            font=("Segoe UI", 13, "bold"),
            bg=self.panel,
            fg=self.white
        ).pack(anchor="w", padx=10, pady=5)

        self.graph_frame = tk.Frame(
            graph_container,
            bg=self.panel
        )
        self.graph_frame.pack(
            fill="both",
            expand=True
        )

    def formula(self, x):
        return x ** 2 + 2 * x + 5

    def generate_data(self):

        self.values = [
            random.randint(1, 50)
            for _ in range(50)
        ]

        self.update_data()

    def update_data(self):

        self.results = [
            self.formula(x)
            for x in self.values
        ]

        self.update_statistics()
        self.update_table()
        self.draw_graph()

    def update_statistics(self):

        self.stat_labels["COUNT"].config(
            text=str(len(self.values))
        )

        self.stat_labels["AVERAGE"].config(
            text=f"{sum(self.values) / len(self.values):.2f}"
        )

        self.stat_labels["MINIMUM"].config(
            text=str(min(self.values))
        )

        self.stat_labels["MAXIMUM"].config(
            text=str(max(self.values))
        )

    def update_table(self):

        for item in self.table.get_children():
            self.table.delete(item)

        for i, (original, calculated) in enumerate(
            zip(self.values, self.results), start=1
        ):

            self.table.insert(
                "",
                "end",
                values=(i, original, calculated)
            )

    def sort_values(self):

        self.values.sort()
        self.update_data()

    def calculate_input(self):

        try:
            x = float(self.input_entry.get())
            result = self.formula(x)

            self.result_label.config(
                text=f"Result: {result:.2f}"
            )

        except ValueError:
            messagebox.showerror(
                "Input error",
                "Please enter a valid number."
            )

    def draw_graph(self):
        if self.figure is None:
            self.figure = Figure(
                figsize=(10, 2.4 if self.compact_layout else 4),
                dpi=100,
                facecolor=self.panel
            )
            self.ax = self.figure.add_subplot(111)
            self.canvas = FigureCanvasTkAgg(
                self.figure,
                master=self.graph_frame
            )
            self.canvas.get_tk_widget().pack(
                fill="both",
                expand=True
            )

        # Remove the previous secondary axis so its lines and scale cannot linger.
        if getattr(self, "original_ax", None) is not None:
            self.original_ax.remove()
            self.original_ax = None

        self.ax.clear()
        self.ax.set_facecolor(self.panel)
        positions = list(range(1, len(self.values) + 1))

        # Keep both series readable despite their very different ranges.
        original_ax = self.ax.twinx()
        original_ax.set_facecolor("none")
        original_ax.plot(
            positions,
            self.values,
            color="#8b7cff",
            marker="o",
            markersize=4,
            linewidth=1.8,
            label="Original Values"
        )
        self.ax.plot(
            positions,
            self.results,
            color="#59d6a5",
            marker="x",
            markersize=4,
            linewidth=1.8,
            label="Calculated Values"
        )

        self.ax.set_title(
            "Original vs Calculated Values",
            color=self.white,
            fontsize=12
        )
        self.ax.set_xlabel("Value number", color=self.muted)
        self.ax.set_ylabel("Calculated Values", color="#59d6a5")
        original_ax.set_ylabel("Original Values", color="#8b7cff")
        self.ax.tick_params(axis="y", colors="#59d6a5")
        original_ax.tick_params(axis="y", colors="#8b7cff")
        self.ax.tick_params(axis="x", colors=self.muted)
        self.ax.grid(alpha=0.3)

        handles, labels = self.ax.get_legend_handles_labels()
        original_handles, original_labels = original_ax.get_legend_handles_labels()
        self.ax.legend(
            handles + original_handles,
            labels + original_labels,
            facecolor="#292e42",
            labelcolor=self.white
        )

        for axis in (self.ax, original_ax):
            for spine in axis.spines.values():
                spine.set_color("#454b60")
        self.original_ax = original_ax

        self.figure.tight_layout()
        self.canvas.draw_idle()


if __name__ == "__main__":

    root = tk.Tk()
    app = DataAnalyzer(root)
    root.mainloop()


