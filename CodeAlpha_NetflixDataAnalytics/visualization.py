
import tkinter as tk
from tkinter import ttk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


BG = "#F1F5F9"
NAVY = "#172554"
SIDEBAR = "#0F172A"
RED = "#E50914"
BLUE = "#2563EB"
WHITE = "#FFFFFF"
TEXT = "#1E293B"


def show_dashboard(results):

    root = tk.Tk()
    root.title("Netflix Data Analytics | CodeAlpha")
    root.geometry("1250x800")
    root.minsize(950, 650)
    root.configure(bg=BG)

    # ================= MAIN LAYOUT =================

    sidebar = tk.Frame(root, bg=SIDEBAR, width=230)
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    main = tk.Frame(root, bg=BG)
    main.pack(side="right", fill="both", expand=True)

    # ================= SIDEBAR HEADING =================

    tk.Label(
        sidebar,
        text="NETFLIX",
        font=("Arial", 23, "bold"),
        bg=SIDEBAR,
        fg=RED
    ).pack(anchor="w", padx=22, pady=(30, 2))

    tk.Label(
        sidebar,
        text="DATA ANALYTICS",
        font=("Arial", 10, "bold"),
        bg=SIDEBAR,
        fg=WHITE
    ).pack(anchor="w", padx=23, pady=(0, 35))

    # ================= HEADER =================

    header = tk.Frame(main, bg=WHITE, height=75)
    header.pack(fill="x")
    header.pack_propagate(False)

    page_title = tk.Label(
        header,
        text="Dashboard Overview",
        font=("Arial", 20, "bold"),
        bg=WHITE,
        fg=NAVY
    )
    page_title.pack(side="left", padx=25, pady=20)

    tk.Label(
        header,
        text="CODEALPHA INTERNSHIP PROJECT",
        font=("Arial", 9, "bold"),
        bg=WHITE,
        fg="#64748B"
    ).pack(side="right", padx=25)

    # ================= SCROLLABLE CONTENT =================

    container = tk.Frame(main, bg=BG)
    container.pack(fill="both", expand=True)

    page_canvas = tk.Canvas(
        container,
        bg=BG,
        highlightthickness=0
    )

    scrollbar = ttk.Scrollbar(
        container,
        orient="vertical",
        command=page_canvas.yview
    )

    content = tk.Frame(page_canvas, bg=BG)

    window_id = page_canvas.create_window(
        (0, 0),
        window=content,
        anchor="nw"
    )

    def update_scroll(event=None):
        page_canvas.configure(
            scrollregion=page_canvas.bbox("all")
        )

    content.bind("<Configure>", update_scroll)

    page_canvas.bind(
        "<Configure>",
        lambda event: page_canvas.itemconfig(
            window_id,
            width=event.width
        )
    )

    page_canvas.configure(
        yscrollcommand=scrollbar.set
    )

    page_canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    def on_mousewheel(event):
        page_canvas.yview_scroll(
            int(-1 * (event.delta / 120)),
            "units"
        )

    def bind_mousewheel(widget):
        widget.bind("<MouseWheel>", on_mousewheel)

        for child in widget.winfo_children():
            bind_mousewheel(child)

    page_canvas.bind("<Enter>", lambda e: bind_mousewheel(content))

    # ================= COMMON FUNCTIONS =================

    def clear_page():

        for widget in content.winfo_children():
            widget.destroy()

        page_canvas.yview_moveto(0)

    def heading(title, subtitle):

        tk.Label(
            content,
            text=title,
            font=("Arial", 21, "bold"),
            bg=BG,
            fg=NAVY
        ).pack(anchor="w", pady=(0, 5))

        tk.Label(
            content,
            text=subtitle,
            font=("Arial", 10),
            bg=BG,
            fg="#64748B"
        ).pack(anchor="w", pady=(0, 18))

    def show_text(text):

        box = tk.Frame(content, bg=WHITE)
        box.pack(fill="both", expand=True)

        scroll = ttk.Scrollbar(box)
        scroll.pack(side="right", fill="y")

        area = tk.Text(
            box,
            font=("Consolas", 11),
            bg=WHITE,
            fg=TEXT,
            wrap="word",
            padx=20,
            pady=20,
            yscrollcommand=scroll.set,
            relief="flat"
        )

        area.pack(fill="both", expand=True)

        scroll.config(command=area.yview)

        area.insert("1.0", text)
        area.config(state="disabled")

    # ================= HOME DASHBOARD =================

    def show_home():

        clear_page()
        page_title.config(text="Dashboard Overview")

        heading(
            "Welcome to Netflix Analytics",
            "Explore the dataset through reports, charts and insights."
        )

        cards = tk.Frame(content, bg=BG)
        cards.pack(fill="x", pady=10)

        movie_count = results["content_types"].get("Movie", 0)
        tv_count = results["content_types"].get("TV Show", 0)

        card_data = [
            ("TOTAL TITLES", results["total"], RED),
            ("MOVIES", movie_count, BLUE),
            ("TV SHOWS", tv_count, "#0F766E"),
            ("DATA COLUMNS", len(results["columns"]), "#7C3AED")
        ]

        for title, value, color in card_data:

            card = tk.Frame(
                cards,
                bg=WHITE,
                highlightbackground="#E2E8F0",
                highlightthickness=1
            )

            card.pack(
                side="left",
                expand=True,
                fill="x",
                padx=6
            )

            tk.Label(
                card,
                text=title,
                font=("Arial", 9, "bold"),
                bg=WHITE,
                fg="#64748B"
            ).pack(anchor="w", padx=15, pady=(17, 5))

            tk.Label(
                card,
                text=f"{value:,}",
                font=("Arial", 24, "bold"),
                bg=WHITE,
                fg=color
            ).pack(anchor="w", padx=15, pady=(0, 17))

        # Project information

        info = tk.Frame(content, bg=WHITE)
        info.pack(fill="both", expand=True, pady=20)

        tk.Label(
            info,
            text="PROJECT INFORMATION",
            font=("Arial", 13, "bold"),
            bg=WHITE,
            fg=NAVY
        ).pack(anchor="w", padx=20, pady=(20, 10))

        details = [
            "Dataset: Netflix Movies and TV Shows",
            f"Total records: {results['total']:,}",
            f"Total variables: {len(results['columns'])}",
            f"Movies: {movie_count:,}",
            f"TV Shows: {tv_count:,}",
            "Analysis: Exploratory Data Analysis and Visualization"
        ]

        for item in details:

            tk.Label(
                info,
                text="• " + item,
                font=("Arial", 11),
                bg=WHITE,
                fg=TEXT
            ).pack(anchor="w", padx=25, pady=5)

    # ================= EDA REPORT =================

    def show_eda():

        clear_page()
        page_title.config(text="EDA Report")

        heading(
            "Exploratory Data Analysis",
            "Dataset structure, missing values and statistical exploration."
        )

        show_text(results["report"])

    # ================= VISUALIZATIONS =================

    def show_visualizations():

        clear_page()
        page_title.config(text="Visualizations & Insights")

        heading(
            "Data Visualization",
            "Select a graph to explore its visual analysis and insights."
        )

        # Graph selection buttons

        button_frame = tk.Frame(content, bg=BG)
        button_frame.pack(fill="x", pady=10)

        graph_area = tk.Frame(
            content,
            bg=WHITE,
            height=430
        )

        graph_area.pack(fill="x", pady=5)
        graph_area.pack_propagate(False)

        # Insight section

        insight_area = tk.Frame(
            content,
            bg="#E0F2FE"
        )

        insight_area.pack(fill="x", pady=12)

        def display_graph(graph_type):

            # Clear previous graph

            for widget in graph_area.winfo_children():
                widget.destroy()

            # Clear previous insight

            for widget in insight_area.winfo_children():
                widget.destroy()

            fig = Figure(
                figsize=(9, 4.5),
                dpi=100
            )

            fig.patch.set_facecolor(WHITE)

            ax = fig.add_subplot(111)

            # CONTENT GRAPH

            if graph_type == "Content":

                labels = list(results["content_types"].keys())
                values = list(results["content_types"].values())

                ax.pie(
                    values,
                    labels=labels,
                    autopct="%1.1f%%",
                    startangle=90,
                    colors=[RED, BLUE],
                    textprops={"fontsize": 11}
                )

                ax.set_title(
                    "Movies vs TV Shows",
                    fontsize=15,
                    fontweight="bold"
                )

                movie = results["content_types"].get("Movie", 0)
                tv = results["content_types"].get("TV Show", 0)

                total = movie + tv

                movie_percentage = (
                    movie / total * 100 if total else 0
                )

                tv_percentage = (
                    tv / total * 100 if total else 0
                )

                insight = (
                    f"Movies account for {movie_percentage:.1f}% "
                    f"of the dataset, while TV Shows account for "
                    f"{tv_percentage:.1f}%. "
                    "Movies are the larger content category."
                )

            # COUNTRIES GRAPH

            elif graph_type == "Countries":

                countries = results["countries"]

                names = [x[0] for x in countries][::-1]
                values = [x[1] for x in countries][::-1]

                bars = ax.barh(
                    names,
                    values,
                    color=BLUE
                )

                ax.set_title(
                    "Top 10 Countries",
                    fontsize=15,
                    fontweight="bold"
                )

                ax.set_xlabel("Number of Titles")

                ax.bar_label(bars, padding=4)

                ax.grid(axis="x", alpha=0.25)
                ax.set_axisbelow(True)

                if countries:

                    top = countries[0]

                    insight = (
                        f"{top[0]} has the highest number of "
                        f"country-title entries ({top[1]}). "
                        "It is the leading country in this dataset."
                    )

                else:

                    insight = "No country data is available."

            # GENRES GRAPH

            else:

                genres = results["genres"]

                names = [x[0] for x in genres][::-1]
                values = [x[1] for x in genres][::-1]

                bars = ax.barh(
                    names,
                    values,
                    color=RED
                )

                ax.set_title(
                    "Top 10 Genres",
                    fontsize=15,
                    fontweight="bold"
                )

                ax.set_xlabel("Number of Titles")

                ax.bar_label(bars, padding=4)

                ax.grid(axis="x", alpha=0.25)
                ax.set_axisbelow(True)

                if genres:

                    top = genres[0]

                    insight = (
                        f"{top[0]} is the most frequently listed "
                        f"genre with {top[1]} entries. "
                        "It is the leading genre in the dataset."
                    )

                else:

                    insight = "No genre data is available."

            # Display graph

            fig.tight_layout()

            canvas = FigureCanvasTkAgg(
                fig,
                master=graph_area
            )

            canvas.draw()

            canvas.get_tk_widget().pack(
                fill="both",
                expand=True
            )

            # Display insight heading

            tk.Label(
                insight_area,
                text="KEY INSIGHT",
                font=("Arial", 13, "bold"),
                bg="#E0F2FE",
                fg=NAVY
            ).pack(
                anchor="w",
                padx=20,
                pady=(15, 8)
            )

            # Display insight text

            tk.Label(
                insight_area,
                text=insight,
                font=("Arial", 11),
                bg="#E0F2FE",
                fg=TEXT,
                wraplength=950,
                justify="left",
                anchor="w"
            ).pack(
                fill="x",
                padx=20,
                pady=(0, 18)
            )

        # Graph buttons

        for name in ["Content", "Countries", "Genres"]:

            tk.Button(
                button_frame,
                text=name,
                command=lambda selected=name: display_graph(selected),
                bg=NAVY,
                fg=WHITE,
                activebackground=BLUE,
                activeforeground=WHITE,
                font=("Arial", 10, "bold"),
                padx=20,
                pady=9,
                relief="flat",
                cursor="hand2"
            ).pack(side="left", padx=6)

        # Default graph

        display_graph("Content")

    # ================= ABOUT DATASET =================

    def show_about():

        clear_page()
        page_title.config(text="About Dataset")

        heading(
            "Netflix Dataset Information",
            "Basic information about the dataset used in this project."
        )

        details = (
            "DATASET: Netflix Movies and TV Shows\n\n"
            f"TOTAL RECORDS: {results['total']}\n\n"
            "VARIABLES:\n\n"
            + "\n".join(results["columns"])
            + "\n\nANALYSIS PURPOSE:\n"
            "To explore Netflix content, identify patterns, "
            "examine missing values and create visual insights."
        )

        show_text(details)

    # ================= NAVIGATION =================

    pages = [
        ("HOME", show_home),
        ("EDA REPORT", show_eda),
        ("VISUALIZATIONS", show_visualizations),
        ("ABOUT DATASET", show_about)
    ]

    for label, function in pages:

        tk.Button(
            sidebar,
            text=label,
            command=function,
            font=("Arial", 10, "bold"),
            bg=SIDEBAR,
            fg=WHITE,
            activebackground="#334155",
            activeforeground=WHITE,
            relief="flat",
            anchor="w",
            padx=22,
            pady=15,
            cursor="hand2"
        ).pack(fill="x", padx=8, pady=3)

    # Sidebar footer

    tk.Label(
        sidebar,
        text="CODEALPHA\nDATA ANALYTICS",
        font=("Arial", 9),
        bg=SIDEBAR,
        fg="#94A3B8",
        justify="left"
    ).pack(
        side="bottom",
        anchor="w",
        padx=22,
        pady=25
    )

    # ================= RUN APPLICATION =================

    show_home()

    root.mainloop()
