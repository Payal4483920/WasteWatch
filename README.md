# WasteWatch - Community Waste Reporting

**Course:** Computational Thinking and Programming (2026CSAE100), Lecture group G26  
**Team:** WasteWatch

WasteWatch is a beginner-friendly Python command-line prototype that lets community members submit waste-related reports, search existing reports, update report status, and view a basic summary dashboard. It also provides the existing Google Forms survey link and QR image.

## Team

| Name | Enrollment ID | GitHub username | Proposed role |
|---|---|---|---|
| Palak Chhabra | s26cseu2018 | palakchhabr401 | Team Leader; UI and survey design |
| Payal Kumari | s26cseu2017 | Payal4483920 | Python integration and report submission |
| Kunal Sharma | s26cseu1999 | kunal2250 | Logic and data management |
| Pratham Kumar Bholotia | s26cseu2005 | pratham2250 | Testing and documentation |

## Requirements

- Python 3.9 or newer
- No third-party package is required to run the main application

## Run

```bash
python wastewatch.py
```

The app creates `data/reports.csv` automatically. Keep this file to preserve submitted records. The survey QR image is `Wastewatch_Survey_QR.png`.

## Features

1. Submit a report with reporter name, location, category, description and priority.
2. View/search reports and filter by status.
3. Update a report to Open, In Progress or Resolved.
4. View totals by status and category, including high-priority unresolved reports.
5. Display the Google Forms survey URL and QR image path; optionally open the form in a browser.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Data and limitations

Reports are saved locally in a CSV file on the computer running the program. This prototype does not upload reports to a central server, verify reporter identity, attach photographs or send notifications. Do not enter sensitive personal information. A shared online deployment would require a backend, access controls, privacy notice and moderation process.

## GitHub setup checklist

Repository URL supplied by the team: https://github.com/Payal4483920/WasteWatch.git. Confirm that the repository is accessible, invite all four members as collaborators, push this project folder, and ensure each member makes their own meaningful commit. Repository ownership, collaborator access and commit history have not been independently verified in this package.

## User testing checklist

Before submission, have at least three people who are not the developers try the menu, report submission, search and status update. Record their consent-free feedback in the report's UI testing section; do not claim these sessions happened until they are completed.
