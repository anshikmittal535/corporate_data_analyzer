

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
import os
import warnings

warnings.filterwarnings("ignore")


class CorporateDataAnalyzer:

    def __init__(self, root):
        self.root = root
        self.root.title("Corporate Data Analyzer")
        self.root.geometry("1450x900")
        self.root.minsize(1100, 700)

        self.df = None
        self.report_df = None
        self.file_path = None

        self.canvas = None
        self.toolbar = None
        self.figure = None

        self.setup_style()
        self.create_interface()

    # -----------------------------------
    # GUI STYLE
    # -----------------------------------

    def setup_style(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TLabel",
            font=("Segoe UI", 10)
        )

        style.configure(
            "TButton",
            font=("Segoe UI", 10, "bold"),
            padding=7
        )

        style.configure(
            "Treeview",
            font=("Segoe UI", 9),
            rowheight=25
        )

        style.configure(
            "Treeview.Heading",
            font=("Segoe UI", 9, "bold")
        )

        style.configure(
            "TLabelframe.Label",
            font=("Segoe UI", 11, "bold")
        )

    # -----------------------------------
    # MAIN INTERFACE
    # -----------------------------------

    def create_interface(self):

        title = tk.Label(
            self.root,
            text="CORPORATE DATA ANALYZER",
            font=("Segoe UI", 21, "bold"),
            bg="#183153",
            fg="white",
            pady=15
        )

        title.pack(fill="x")

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.analysis_tab = ttk.Frame(self.notebook)
        self.data_tab = ttk.Frame(self.notebook)

        self.notebook.add(
            self.analysis_tab,
            text="Analysis Dashboard"
        )

        self.notebook.add(
            self.data_tab,
            text="Data Preview"
        )

        self.create_analysis_tab()
        self.create_data_tab()

    # -----------------------------------
    # ANALYSIS TAB
    # -----------------------------------

    def create_analysis_tab(self):

        # FILE SELECTION

        file_frame = ttk.LabelFrame(
            self.analysis_tab,
            text="File Selection & Dataset Information",
            padding=10
        )

        file_frame.pack(fill="x", padx=8, pady=5)

        self.file_entry = ttk.Entry(
            file_frame,
            width=75
        )

        self.file_entry.pack(
            side="left",
            padx=5,
            fill="x",
            expand=True
        )

        ttk.Button(
            file_frame,
            text="Browse File",
            command=self.browse_file
        ).pack(side="left", padx=5)

        ttk.Button(
            file_frame,
            text="READ DATA",
            command=self.read_data
        ).pack(side="left", padx=5)

        self.info_label = ttk.Label(
            self.analysis_tab,
            text="No dataset loaded.",
            font=("Segoe UI", 10, "bold")
        )

        self.info_label.pack(
            anchor="w",
            padx=15,
            pady=5
        )

        # REPORT BUILDER

        report_frame = ttk.LabelFrame(
            self.analysis_tab,
            text="REPORT BUILDER",
            padding=10
        )

        report_frame.pack(
            fill="x",
            padx=8,
            pady=5
        )

        ttk.Label(
            report_frame,
            text="Group By Column:"
        ).grid(row=0, column=0, padx=5, pady=8)

        self.group_var = tk.StringVar()

        self.group_combo = ttk.Combobox(
            report_frame,
            textvariable=self.group_var,
            state="readonly",
            width=25
        )

        self.group_combo.grid(
            row=0,
            column=1,
            padx=5
        )

        ttk.Label(
            report_frame,
            text="Value Column:"
        ).grid(row=0, column=2, padx=5)

        self.value_var = tk.StringVar()

        self.value_combo = ttk.Combobox(
            report_frame,
            textvariable=self.value_var,
            state="readonly",
            width=25
        )

        self.value_combo.grid(
            row=0,
            column=3,
            padx=5
        )

        ttk.Label(
            report_frame,
            text="Aggregation:"
        ).grid(row=0, column=4, padx=5)

        self.agg_var = tk.StringVar(value="sum")

        self.agg_combo = ttk.Combobox(
            report_frame,
            textvariable=self.agg_var,
            values=[
                "sum",
                "mean",
                "average",
                "max",
                "min",
                "count",
                "median"
            ],
            state="readonly",
            width=15
        )

        self.agg_combo.grid(
            row=0,
            column=5,
            padx=5
        )

        ttk.Button(
            report_frame,
            text="EXPORT REPORT",
            command=self.export_report
        ).grid(
            row=0,
            column=6,
            padx=10
        )

        # CHART BUILDER

        chart_frame = ttk.LabelFrame(
            self.analysis_tab,
            text="CHART BUILDER",
            padding=10
        )

        chart_frame.pack(
            fill="x",
            padx=8,
            pady=5
        )

        ttk.Label(
            chart_frame,
            text="Chart Type:"
        ).grid(row=0, column=0, padx=5)

        self.chart_type_var = tk.StringVar(
            value="Bar Chart"
        )

        self.chart_type_combo = ttk.Combobox(
            chart_frame,
            textvariable=self.chart_type_var,
            values=[
                "Bar Chart",
                "Column Chart",
                "Line Chart",
                "Pie Chart"
            ],
            state="readonly",
            width=20
        )

        self.chart_type_combo.grid(
            row=0,
            column=1,
            padx=5
        )

        ttk.Label(
            chart_frame,
            text="Category Column:"
        ).grid(row=0, column=2, padx=5)

        self.chart_group_var = tk.StringVar()

        self.chart_group_combo = ttk.Combobox(
            chart_frame,
            textvariable=self.chart_group_var,
            state="readonly",
            width=25
        )

        self.chart_group_combo.grid(
            row=0,
            column=3,
            padx=5
        )

        ttk.Label(
            chart_frame,
            text="Value Column:"
        ).grid(row=0, column=4, padx=5)

        self.chart_value_var = tk.StringVar()

        self.chart_value_combo = ttk.Combobox(
            chart_frame,
            textvariable=self.chart_value_var,
            state="readonly",
            width=25
        )

        self.chart_value_combo.grid(
            row=0,
            column=5,
            padx=5
        )

        ttk.Button(
            chart_frame,
            text="EXPORT CHART",
            command=self.export_chart
        ).grid(
            row=0,
            column=6,
            padx=10
        )

        # PREVIEW BUTTONS

        button_frame = ttk.Frame(self.analysis_tab)
        button_frame.pack(fill="x", padx=8, pady=8)

        button_frame.columnconfigure(0, weight=1)
        button_frame.columnconfigure(1, weight=1)

        ttk.Button(
            button_frame,
            text="PREVIEW REPORT",
            command=self.preview_report
        ).grid(
            row=0,
            column=0,
            sticky="ew",
            padx=5
        )

        ttk.Button(
            button_frame,
            text="PREVIEW CHART",
            command=self.preview_chart
        ).grid(
            row=0,
            column=1,
            sticky="ew",
            padx=5
        )

        # SIDE-BY-SIDE PREVIEW

        preview_container = ttk.Frame(self.analysis_tab)

        preview_container.pack(
            fill="both",
            expand=True,
            padx=8,
            pady=5
        )

        preview_container.columnconfigure(0, weight=1)
        preview_container.columnconfigure(1, weight=1)
        preview_container.rowconfigure(0, weight=1)

        # REPORT PREVIEW

        report_preview_frame = ttk.LabelFrame(
            preview_container,
            text="REPORT PREVIEW",
            padding=5
        )

        report_preview_frame.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=4
        )

        self.report_tree = ttk.Treeview(
            report_preview_frame,
            show="headings"
        )

        report_scroll_y = ttk.Scrollbar(
            report_preview_frame,
            orient="vertical",
            command=self.report_tree.yview
        )

        report_scroll_x = ttk.Scrollbar(
            report_preview_frame,
            orient="horizontal",
            command=self.report_tree.xview
        )

        self.report_tree.configure(
            yscrollcommand=report_scroll_y.set,
            xscrollcommand=report_scroll_x.set
        )

        self.report_tree.pack(
            side="top",
            fill="both",
            expand=True
        )

        report_scroll_y.pack(
            side="right",
            fill="y"
        )

        report_scroll_x.pack(
            side="bottom",
            fill="x"
        )

        # CHART PREVIEW

        self.chart_preview_frame = ttk.LabelFrame(
            preview_container,
            text="CHART PREVIEW",
            padding=5
        )

        self.chart_preview_frame.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=4
        )

        self.chart_placeholder = ttk.Label(
            self.chart_preview_frame,
            text="Your chart will appear here.",
            font=("Segoe UI", 12)
        )

        self.chart_placeholder.pack(
            expand=True
        )

    # -----------------------------------
    # DATA PREVIEW TAB
    # -----------------------------------

    def create_data_tab(self):

        frame = ttk.Frame(self.data_tab)
        frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.data_tree = ttk.Treeview(
            frame,
            show="headings"
        )

        scroll_y = ttk.Scrollbar(
            frame,
            orient="vertical",
            command=self.data_tree.yview
        )

        scroll_x = ttk.Scrollbar(
            frame,
            orient="horizontal",
            command=self.data_tree.xview
        )

        self.data_tree.configure(
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set
        )

        self.data_tree.pack(
            side="top",
            fill="both",
            expand=True
        )

        scroll_y.pack(
            side="right",
            fill="y"
        )

        scroll_x.pack(
            side="bottom",
            fill="x"
        )

    # -----------------------------------
    # FILE BROWSE
    # -----------------------------------

    def browse_file(self):

        path = filedialog.askopenfilename(
            filetypes=[
                ("Supported Files", "*.xlsx *.xls *.csv"),
                ("Excel Files", "*.xlsx *.xls"),
                ("CSV Files", "*.csv")
            ]
        )

        if path:
            self.file_path = path

            self.file_entry.delete(0, tk.END)
            self.file_entry.insert(0, path)

    # -----------------------------------
    # READ DATA
    # -----------------------------------

    def read_data(self):

        path = self.file_entry.get().strip()

        if not path:
            messagebox.showerror(
                "Error",
                "Please select a file first."
            )
            return

        try:

            if path.lower().endswith(".csv"):

                try:
                    df = pd.read_csv(
                        path,
                        encoding="utf-8-sig"
                    )

                except UnicodeDecodeError:
                    df = pd.read_csv(
                        path,
                        encoding="latin1"
                    )

            elif path.lower().endswith((".xlsx", ".xls")):

                df = pd.read_excel(path)

            else:
                messagebox.showerror(
                    "Error",
                    "Unsupported file format."
                )
                return

            if df.empty:
                messagebox.showwarning(
                    "Warning",
                    "The selected file contains no data."
                )
                return

            # Make every column name a string.
            df.columns = [
                str(col) for col in df.columns
            ]

            # Avoid duplicate column names.
            if df.columns.duplicated().any():
                messagebox.showerror(
                    "Error",
                    "Duplicate column headings found. Please rename them."
                )
                return

            self.df = df.copy()
            self.file_path = path

            self.report_df = None

            self.reset_report_preview()
            self.reset_chart()

            self.detect_columns()

            self.info_label.config(
                text=(
                    f"Total Rows: {len(self.df)}    |    "
                    f"Total Columns: {len(self.df.columns)}    |    "
                    f"Text Columns: {len(self.text_columns)}    |    "
                    f"Numeric Columns: {len(self.numeric_columns)}"
                )
            )

            self.display_dataframe(
                self.data_tree,
                self.df
            )

            messagebox.showinfo(
                "Success",
                "Dataset loaded successfully!"
            )

        except Exception as e:

            messagebox.showerror(
                "Data Loading Error",
                str(e)
            )

    # -----------------------------------
    # DETECT TEXT AND NUMERIC COLUMNS
    # -----------------------------------

    def detect_columns(self):

        self.text_columns = []
        self.numeric_columns = []

        for col in self.df.columns:

            series = self.df[col]

            converted = pd.to_numeric(
                series.astype("string").str.replace(
                    ",",
                    "",
                    regex=False
                ).str.replace(
                    "₹",
                    "",
                    regex=False
                ).str.replace(
                    "Rs.",
                    "",
                    regex=False
                ),
                errors="coerce"
            )

            non_empty = series.notna().sum()

            if non_empty > 0 and converted.notna().sum() == non_empty:

                self.numeric_columns.append(str(col))
                self.df[col] = converted

            elif pd.api.types.is_numeric_dtype(series):

                self.numeric_columns.append(str(col))

            else:

                self.text_columns.append(str(col))

        self.group_combo["values"] = self.text_columns
        self.chart_group_combo["values"] = self.text_columns

        self.value_combo["values"] = self.numeric_columns
        self.chart_value_combo["values"] = self.numeric_columns

        if self.text_columns:

            self.group_var.set(self.text_columns[0])
            self.chart_group_var.set(self.text_columns[0])

        else:

            self.group_var.set("")
            self.chart_group_var.set("")

        if self.numeric_columns:

            self.value_var.set(self.numeric_columns[0])
            self.chart_value_var.set(self.numeric_columns[0])

        else:

            self.value_var.set("")
            self.chart_value_var.set("")

    # -----------------------------------
    # DISPLAY DATAFRAME IN TREEVIEW
    # -----------------------------------

    def display_dataframe(self, tree, dataframe):

        tree.delete(*tree.get_children())

        columns = [
            str(col) for col in dataframe.columns
        ]

        tree["columns"] = columns

        for col in columns:

            tree.heading(
                col,
                text=str(col)
            )

            tree.column(
                col,
                width=130,
                minwidth=80,
                anchor="center"
            )

        for _, row in dataframe.iterrows():

            values = []

            for value in row:

                if pd.isna(value):
                    values.append("")

                elif isinstance(
                    value,
                    (float, np.floating)
                ):
                    values.append(
                        f"{float(value):,.2f}"
                    )

                elif isinstance(
                    value,
                    (int, np.integer)
                ):
                    values.append(str(value))

                else:
                    values.append(str(value))

            tree.insert(
                "",
                "end",
                values=values
            )

    # -----------------------------------
    # REPORT PREVIEW
    # -----------------------------------

    def preview_report(self):

        if self.df is None:

            messagebox.showerror(
                "Error",
                "Please read the dataset first."
            )
            return

        group_col = self.group_var.get()
        value_col = self.value_var.get()
        aggregation = self.agg_var.get()

        if not group_col or not value_col:

            messagebox.showerror(
                "Error",
                "Please select Group By and Value Column."
            )
            return

        if group_col not in self.df.columns:
            return

        if value_col not in self.df.columns:
            return

        try:

            operation = aggregation

            if operation == "average":
                operation = "mean"

            temp_df = self.df[
                [group_col, value_col]
            ].copy()

            temp_df[value_col] = pd.to_numeric(
                temp_df[value_col],
                errors="coerce"
            )

            if operation == "count":

                result = temp_df.groupby(
                    group_col,
                    dropna=False
                )[value_col].count()

            else:

                result = temp_df.groupby(
                    group_col,
                    dropna=False
                )[value_col].agg(operation)

            result = result.reset_index()

            result = result.sort_values(
                by=value_col,
                ascending=False,
                na_position="last"
            )

            self.report_df = result

            self.display_dataframe(
                self.report_tree,
                self.report_df
            )

        except Exception as e:

            messagebox.showerror(
                "Report Error",
                str(e)
            )

    # -----------------------------------
    # EXPORT REPORT
    # -----------------------------------

    def export_report(self):

        if self.report_df is None:

            messagebox.showwarning(
                "Warning",
                "Please preview the report first."
            )
            return

        folder = os.path.dirname(self.file_path)

        output_path = filedialog.asksaveasfilename(
            initialdir=folder,
            initialfile="Generated_Report.xlsx",
            defaultextension=".xlsx",
            filetypes=[
                ("Excel File", "*.xlsx"),
                ("CSV File", "*.csv")
            ]
        )

        if not output_path:
            return

        try:

            if output_path.lower().endswith(".csv"):

                self.report_df.to_csv(
                    output_path,
                    index=False
                )

            else:

                self.report_df.to_excel(
                    output_path,
                    index=False
                )

            messagebox.showinfo(
                "Success",
                f"Report exported successfully!\n{output_path}"
            )

        except Exception as e:

            messagebox.showerror(
                "Export Error",
                str(e)
            )

    # -----------------------------------
    # CHART DATA PREPARATION
    # -----------------------------------

    def prepare_chart_data(self):

        if self.df is None:
            raise ValueError(
                "Please read the dataset first."
            )

        category = self.chart_group_var.get()
        value = self.chart_value_var.get()

        if not category or not value:

            raise ValueError(
                "Please select Category Column and Value Column."
            )

        if category not in self.df.columns:
            raise ValueError("Invalid category column.")

        if value not in self.df.columns:
            raise ValueError("Invalid value column.")

        temp = self.df[
            [category, value]
        ].copy()

        # Convert categories to strings.
        temp[category] = (
            temp[category]
            .fillna("Unknown")
            .astype(str)
        )

        # Convert values to numeric.
        temp[value] = pd.to_numeric(
            temp[value],
            errors="coerce"
        )

        temp = temp.dropna(
            subset=[value]
        )

        if temp.empty:
            raise ValueError(
                "No valid numeric values available for chart."
            )

        # Aggregate duplicate categories.
        chart_data = temp.groupby(
            category,
            as_index=False,
            sort=False
        )[value].sum()

        chart_data[value] = pd.to_numeric(
            chart_data[value],
            errors="coerce"
        )

        chart_data = chart_data.dropna(
            subset=[value]
        )

        if chart_data.empty:
            raise ValueError(
                "No valid chart data available."
            )

        # Limit categories for readability.
        chart_data = chart_data.sort_values(
            by=value,
            ascending=False
        ).head(20)

        labels = [
            str(item)
            for item in chart_data[category].tolist()
        ]

        values = [
            float(item)
            for item in chart_data[value].tolist()
        ]

        if not np.isfinite(values).all():
            raise ValueError(
                "Chart contains invalid numeric values."
            )

        return labels, values, category, value

    # -----------------------------------
    # PREVIEW CHART
    # -----------------------------------

    def preview_chart(self):

        try:

            labels, values, category, value = (
                self.prepare_chart_data()
            )

            chart_type = self.chart_type_var.get()

            # Clear previous chart.
            self.reset_chart()

            self.figure = Figure(
                figsize=(6, 4),
                dpi=100,
                layout="constrained"
            )

            ax = self.figure.add_subplot(111)

            positions = np.arange(len(labels))

            if chart_type == "Bar Chart":

                ax.barh(
                    positions,
                    values
                )

                ax.set_yticks(positions)
                ax.set_yticklabels(
                    labels,
                    fontsize=8
                )

                ax.invert_yaxis()

                ax.set_xlabel(str(value))
                ax.set_ylabel(str(category))

            elif chart_type == "Column Chart":

                ax.bar(
                    positions,
                    values
                )

                ax.set_xticks(positions)

                ax.set_xticklabels(
                    labels,
                    rotation=45,
                    ha="right",
                    fontsize=8
                )

                ax.set_xlabel(str(category))
                ax.set_ylabel(str(value))

            elif chart_type == "Line Chart":

                ax.plot(
                    positions,
                    values,
                    marker="o",
                    linewidth=2
                )

                ax.set_xticks(positions)

                ax.set_xticklabels(
                    labels,
                    rotation=45,
                    ha="right",
                    fontsize=8
                )

                ax.set_xlabel(str(category))
                ax.set_ylabel(str(value))

                ax.grid(
                    True,
                    alpha=0.3
                )

            elif chart_type == "Pie Chart":

                if any(v < 0 for v in values):
                    raise ValueError(
                        "Pie chart cannot display negative values."
                    )

                if sum(values) <= 0:
                    raise ValueError(
                        "Pie chart requires positive total values."
                    )

                ax.pie(
                    values,
                    labels=labels,
                    autopct="%1.1f%%",
                    startangle=90,
                    textprops={"fontsize": 8}
                )

                ax.axis("equal")

            ax.set_title(
                f"{chart_type}: {value} by {category}",
                fontsize=11,
                fontweight="bold"
            )

            self.canvas = FigureCanvasTkAgg(
                self.figure,
                master=self.chart_preview_frame
            )

            self.canvas.draw()

            canvas_widget = self.canvas.get_tk_widget()

            canvas_widget.pack(
                fill="both",
                expand=True
            )

            self.toolbar = NavigationToolbar2Tk(
                self.canvas,
                self.chart_preview_frame
            )

            self.toolbar.update()

            self.canvas.draw_idle()

        except Exception as e:

            messagebox.showerror(
                "Chart Error",
                str(e)
            )

    # -----------------------------------
    # EXPORT CHART
    # -----------------------------------

    def export_chart(self):

        if self.figure is None:

            messagebox.showwarning(
                "Warning",
                "Please preview a chart first."
            )
            return

        folder = os.path.dirname(self.file_path)

        output_path = filedialog.asksaveasfilename(
            initialdir=folder,
            initialfile="Generated_Chart.png",
            defaultextension=".png",
            filetypes=[
                ("PNG Image", "*.png"),
                ("PDF File", "*.pdf"),
                ("JPEG Image", "*.jpg")
            ]
        )

        if not output_path:
            return

        try:

            self.figure.savefig(
                output_path,
                dpi=300,
                bbox_inches="tight"
            )

            messagebox.showinfo(
                "Success",
                f"Chart exported successfully!\n{output_path}"
            )

        except Exception as e:

            messagebox.showerror(
                "Export Error",
                str(e)
            )

    # -----------------------------------
    # RESET REPORT
    # -----------------------------------

    def reset_report_preview(self):

        self.report_tree.delete(
            *self.report_tree.get_children()
        )

        self.report_tree["columns"] = []

    # -----------------------------------
    # RESET CHART
    # -----------------------------------

    def reset_chart(self):

        if self.canvas is not None:

            self.canvas.get_tk_widget().destroy()
            self.canvas = None

        if self.toolbar is not None:

            self.toolbar.destroy()
            self.toolbar = None

        if self.figure is not None:

            plt.close(self.figure)
            self.figure = None

        for widget in self.chart_preview_frame.winfo_children():
            widget.destroy()

        self.chart_placeholder = ttk.Label(
            self.chart_preview_frame,
            text="Your chart will appear here.",
            font=("Segoe UI", 12)
        )

        self.chart_placeholder.pack(
            expand=True
        )


# -----------------------------------
# RUN APPLICATION
# -----------------------------------

if __name__ == "__main__":

    root = tk.Tk()

    app = CorporateDataAnalyzer(root)

    root.mainloop()
