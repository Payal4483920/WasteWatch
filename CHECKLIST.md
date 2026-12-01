# WasteWatch - before KMS upload

The draft project and report are prepared. Complete these team-owned items before final submission:

1. **GitHub:** Create a repository named `WasteWatch`, add all four members, push the project files, and make sure each member makes a meaningful commit from their own account. Replace `https://github.com/Payal4483920/WasteWatch.git` in the report with the real repository URL.
2. **User prototype test:** Ask at least three non-developer users to try report submission, search and status update. Record what they tried, any difficulty, and what changed. The current report correctly marks this as pending.
3. **Contribution matrix:** Review every Led/Helped cell with all four members and edit it to reflect work that actually happened. Do not sign an inaccurate table.
4. **Milestone 1:** Confirm whether the team changed since Milestone 1 and update the relevant statement in Section 1 and Section 2.
5. **Open the report PDF:** Confirm names, enrollment IDs, roles, GitHub usernames and the actual repo URL before uploading.

## Run the project

```bash
python wastewatch.py
```

## Run automated tests

```bash
python -m unittest discover -s tests -v
```

All five included automated tests passed when this package was built. The program stores reports locally in `data/reports.csv`.
