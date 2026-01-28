import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from data.loader import load_excel
from charts.plotter import create_plot


class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Gràfics des d'Excel")
        self.geometry("400x200")

        self.plot_type = tk.StringVar(value="line")

        self._build_ui()

    def _build_ui(self):
        ttk.Label(self, text="Tipus de gràfic:").pack(pady=5)

        ttk.Radiobutton(
            self, text="Línies", variable=self.plot_type, value="line"
        ).pack()
        ttk.Radiobutton(
            self, text="Barres", variable=self.plot_type, value="bar"
        ).pack()

        ttk.Button(
            self, text="Pujar Excel", command=self.open_file
        ).pack(pady=15)

    def open_file(self):
        path = filedialog.askopenfilename(
            filetypes=[("Excel files", "*.xlsx")]
        )

        if not path:
            return

        try:
            df = load_excel(path)
            fig = create_plot(df, self.plot_type.get())
            self.show_plot(fig)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def show_plot(self, fig):
        window = tk.Toplevel(self)
        window.title("Resultat")

        canvas = FigureCanvasTkAgg(fig, master=window)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
