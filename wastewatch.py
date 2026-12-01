"""WasteWatch: a lightweight waste-issue reporting and survey helper.

Run with: python wastewatch.py
The program uses only Python's standard library. Reports are stored in data/reports.csv.
"""

from __future__ import annotations

import csv
import os
import sys
import webbrowser
from collections import Counter
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path
from typing import Iterable, Optional

PROJECT_DIR = Path(__file__).resolve().parent
DATA_DIR = PROJECT_DIR / "data"
DATA_FILE = DATA_DIR / "reports.csv"
QR_FILE = PROJECT_DIR / "Wastewatch_Survey_QR.png"
SURVEY_URL = (
    "https://docs.google.com/forms/d/e/1FAIpQLSdK92SnH9n2Y4gDzfAlb3TlAFD_Qxnv2pm07FCto1FiAuAh7A/viewform"
)
CATEGORIES = ("Litter", "Overflowing bin", "Illegal dumping", "Plastic waste", "Other")
STATUSES = ("Open", "In Progress", "Resolved")
PRIORITIES = ("Low", "Medium", "High")
FIELDNAMES = (
    "report_id", "submitted_at", "reporter", "location", "category",
    "description", "priority", "status",
)


@dataclass
class WasteReport:
    """One report submitted by a community member (Activity 6: object model)."""
    report_id: str
    submitted_at: str
    reporter: str
    location: str
    category: str
    description: str
    priority: str
    status: str = "Open"


def ensure_storage(path: Path = DATA_FILE) -> None:
    """Create the data folder and CSV header when the file does not exist."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        with path.open("w", newline="", encoding="utf-8") as handle:
            csv.DictWriter(handle, fieldnames=FIELDNAMES).writeheader()


def load_reports(path: Path = DATA_FILE) -> list[WasteReport]:
    ensure_storage(path)
    reports: list[WasteReport] = []
    with path.open("r", newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if all(row.get(field) is not None for field in FIELDNAMES):
                reports.append(WasteReport(**{key: row[key] for key in FIELDNAMES}))
    return reports


def save_reports(reports: Iterable[WasteReport], path: Path = DATA_FILE) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDNAMES)
        writer.writeheader()
        for report in reports:
            writer.writerow(asdict(report))


def next_report_id(reports: Iterable[WasteReport]) -> str:
    """Generate the next sequential WW identifier."""
    numbers = [int(item.report_id.split("-")[-1]) for item in reports
               if item.report_id.startswith("WW-") and item.report_id.split("-")[-1].isdigit()]
    return f"WW-{max(numbers, default=0) + 1:04d}"


def validate_text(value: str, field_name: str, min_length: int = 2) -> str:
    value = value.strip()
    if len(value) < min_length:
        raise ValueError(f"{field_name} must contain at least {min_length} characters.")
    return value


def add_report(reporter: str, location: str, category: str, description: str,
               priority: str = "Medium", path: Path = DATA_FILE) -> WasteReport:
    """Validate and save a new waste report (Feature F1)."""
    reporter = validate_text(reporter, "Reporter name")
    location = validate_text(location, "Location")
    description = validate_text(description, "Description", 5)
    if category not in CATEGORIES:
        raise ValueError("Please select a valid waste category.")
    if priority not in PRIORITIES:
        raise ValueError("Please select Low, Medium, or High priority.")
    reports = load_reports(path)
    report = WasteReport(
        report_id=next_report_id(reports),
        submitted_at=datetime.now().isoformat(timespec="minutes"),
        reporter=reporter,
        location=location,
        category=category,
        description=description,
        priority=priority,
    )
    reports.append(report)
    save_reports(reports, path)
    return report


def find_reports(query: str = "", status: str = "All",
                 path: Path = DATA_FILE) -> list[WasteReport]:
    """Search reports by ID, name, location, category, or description (F2)."""
    query = query.strip().casefold()
    if status != "All" and status not in STATUSES:
        raise ValueError("Invalid status filter.")
    matches = []
    for report in load_reports(path):
        searchable = " ".join((report.report_id, report.reporter, report.location,
                               report.category, report.description, report.priority)).casefold()
        if (not query or query in searchable) and (status == "All" or report.status == status):
            matches.append(report)
    return matches


def update_report_status(report_id: str, new_status: str,
                         path: Path = DATA_FILE) -> bool:
    """Update the status of an existing report (F3)."""
    if new_status not in STATUSES:
        raise ValueError("Status must be Open, In Progress, or Resolved.")
    reports = load_reports(path)
    for report in reports:
        if report.report_id.casefold() == report_id.strip().casefold():
            report.status = new_status
            save_reports(reports, path)
            return True
    return False


def build_summary(path: Path = DATA_FILE) -> dict:
    """Return report totals and category/status counts (F4; Activity 7)."""
    reports = load_reports(path)
    return {
        "total": len(reports),
        "by_status": Counter(item.status for item in reports),
        "by_category": Counter(item.category for item in reports),
        "high_priority_open": sum(1 for item in reports
                                   if item.priority == "High" and item.status != "Resolved"),
    }


def print_reports(reports: list[WasteReport]) -> None:
    if not reports:
        print("No matching reports found.")
        return
    print("\nID       | Category         | Location             | Priority | Status")
    print("-" * 78)
    for item in reports:
        print(f"{item.report_id:<8} | {item.category:<16} | {item.location[:20]:<20} | "
              f"{item.priority:<8} | {item.status}")
    print(f"\n{len(reports)} report(s) shown.")


def prompt_choice(prompt: str, choices: tuple[str, ...]) -> str:
    print(" / ".join(f"{index}. {value}" for index, value in enumerate(choices, 1)))
    raw = input(prompt).strip()
    if not raw.isdigit() or not 1 <= int(raw) <= len(choices):
        raise ValueError("Invalid choice. Enter one of the displayed numbers.")
    return choices[int(raw) - 1]


def menu() -> None:
    print("\n========== WASTEWATCH ==========")
    print("1. Submit a waste report")
    print("2. View / search reports")
    print("3. Update report status")
    print("4. View dashboard summary")
    print("5. Open survey / show QR location")
    print("0. Exit")


def run_app() -> None:
    ensure_storage()
    print("Welcome to WasteWatch - Community Waste Reporting")
    while True:
        menu()
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                print("\n-- Submit a waste report --")
                reporter = input("Your name: ")
                location = input("Waste location: ")
                category = prompt_choice("Category number: ", CATEGORIES)
                description = input("Describe the issue: ")
                priority = prompt_choice("Priority number: ", PRIORITIES)
                saved = add_report(reporter, location, category, description, priority)
                print(f"Report submitted successfully. Your ID is {saved.report_id}.")
            elif choice == "2":
                query = input("Search text (press Enter for all): ")
                status = prompt_choice("Status filter: ", ("All",) + STATUSES)
                print_reports(find_reports(query, status))
            elif choice == "3":
                report_id = input("Report ID: ").strip()
                new_status = prompt_choice("New status number: ", STATUSES)
                if update_report_status(report_id, new_status):
                    print(f"{report_id} updated to {new_status}.")
                else:
                    print("Report ID not found. No changes were made.")
            elif choice == "4":
                summary = build_summary()
                print("\n-- WasteWatch Dashboard --")
                print(f"Total reports: {summary['total']}")
                for status in STATUSES:
                    print(f"{status}: {summary['by_status'].get(status, 0)}")
                print("Reports by category:")
                for category in CATEGORIES:
                    print(f"  {category}: {summary['by_category'].get(category, 0)}")
                print(f"High-priority unresolved reports: {summary['high_priority_open']}")
            elif choice == "5":
                print(f"Survey link: {SURVEY_URL}")
                if QR_FILE.exists():
                    print(f"Survey QR image: {QR_FILE}")
                else:
                    print("QR image not found. Use the survey link above.")
                answer = input("Open survey in your browser? (y/n): ").strip().lower()
                if answer == "y":
                    opened = webbrowser.open(SURVEY_URL)
                    print("Browser launch requested." if opened else "Could not launch browser; use the link above.")
            elif choice == "0":
                print("Thank you for using WasteWatch. Goodbye!")
                break
            else:
                print("Invalid menu option. Please enter 0-5.")
        except ValueError as error:
            print(f"Input error: {error}")
        except (OSError, csv.Error) as error:
            print(f"Storage error: {error}")


if __name__ == "__main__":
    try:
        run_app()
    except (KeyboardInterrupt, EOFError):
        print("\nWasteWatch closed safely.")
        sys.exit(0)
