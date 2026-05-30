#!/usr/bin/env python3
import os
import sys
import urllib.request
import urllib.parse
import json


OMDB_API_KEY = os.environ.get("OMDB_API_KEY", "")


def fetch_movie(title: str) -> dict | None:
    if not OMDB_API_KEY:
        print("Error: set the OMDB_API_KEY environment variable (get a free key at https://www.omdbapi.com/apikey.aspx)")
        sys.exit(1)
    params = urllib.parse.urlencode({"apikey": OMDB_API_KEY, "t": title})
    url = f"http://www.omdbapi.com/?{params}"
    with urllib.request.urlopen(url) as resp:
        data = json.loads(resp.read())
    if data.get("Response") == "False":
        return None
    return data


def print_table(rows: list[dict], columns: list[tuple[str, str]]) -> None:
    headers = [label for label, _ in columns]
    widths = [len(h) for h in headers]
    for row in rows:
        for i, (_, key) in enumerate(columns):
            widths[i] = max(widths[i], len(str(row.get(key, ""))))

    sep = "+" + "+".join("-" * (w + 2) for w in widths) + "+"
    def fmt_row(values):
        return "|" + "|".join(f" {str(v):<{w}} " for v, w in zip(values, widths)) + "|"

    print(sep)
    print(fmt_row(headers))
    print(sep)
    for row in rows:
        print(fmt_row([row.get(key, "") for _, key in columns]))
    print(sep)


def main():
    if len(sys.argv) == 3:
        title = sys.argv[1].strip()
        rating_str = sys.argv[2].strip()
    else:
        title = input("Movie title: ").strip()
        if not title:
            print("No title entered.")
            sys.exit(1)
        rating_str = input("Your rating (e.g. 8/10 or 4/5): ").strip()
        if not rating_str:
            print("No rating entered.")
            sys.exit(1)

    print(f"Looking up '{title}' on OMDB...")
    data = fetch_movie(title)
    if data is None:
        print(f"Movie not found: {title}")
        sys.exit(1)

    row = {
        "date":     data.get("Year", "N/A"),
        "title":    data.get("Title", title),
        "director": data.get("Director", "N/A"),
        "rating":   rating_str,
    }
    columns = [
        ("Date",     "date"),
        ("Title",    "title"),
        ("Director", "director"),
        ("Rating",   "rating"),
    ]
    print()
    print_table([row], columns)


if __name__ == "__main__":
    main()
