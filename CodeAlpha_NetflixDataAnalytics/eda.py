
import csv
from collections import Counter

def run_eda():

    with open("netflix_titles.csv", encoding="utf-8") as file:
        data = list(csv.DictReader(file))

    total_records = len(data)
    columns = list(data[0].keys())

    # Missing values
    missing = {}
    for col in columns:
        missing[col] = sum(
            1 for row in data if not row[col].strip()
        )

    # Movies and TV Shows
    content_types = Counter(row["type"] for row in data)

    # Countries
    countries = Counter()
    for row in data:
        for country in row["country"].split(","):
            country = country.strip()
            if country:
                countries[country] += 1

    # Genres
    genres = Counter()
    for row in data:
        for genre in row["listed_in"].split(","):
            genre = genre.strip()
            if genre:
                genres[genre] += 1

    top_countries = countries.most_common(10)
    top_genres = genres.most_common(10)

    # Create EDA report
    report = "NETFLIX DATASET - EDA REPORT\n"
    report += "=" * 40 + "\n\n"
    report += f"Total Records: {total_records}\n"
    report += f"Total Columns: {len(columns)}\n\n"

    report += "MISSING VALUES:\n"
    for col, count in missing.items():
        report += f"{col}: {count}\n"

    report += "\nCONTENT TYPES:\n"
    for name, count in content_types.items():
        report += f"{name}: {count}\n"

    report += "\nTOP 10 COUNTRIES:\n"
    for name, count in top_countries:
        report += f"{name}: {count}\n"

    report += "\nTOP 10 GENRES:\n"
    for name, count in top_genres:
        report += f"{name}: {count}\n"

    with open("EDA_Report.txt", "w", encoding="utf-8") as file:
        file.write(report)

    return {
        "total": total_records,
        "columns": columns,
        "missing": missing,
        "content_types": content_types,
        "countries": top_countries,
        "genres": top_genres,
        "report": report
    }
