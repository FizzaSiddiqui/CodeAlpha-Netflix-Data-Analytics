
from eda import run_eda
from visualization import show_dashboard

if __name__ == "__main__":
    print("Loading Netflix Analytics...")

    results = run_eda()

    print("EDA completed successfully.")
    print("Opening application...")

    show_dashboard(results)
