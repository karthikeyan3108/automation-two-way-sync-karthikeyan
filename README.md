# Automation Two-Way Sync

## Overview
This project automates two-way synchronization between a local JSON-based Task Tracker and Google Sheets using Python and the Google Sheets API. It detects changes in both systems, synchronizes updates automatically, and maintains data consistency while minimizing manual intervention.
It eliminates manual updates by keeping both systems synchronized in near real time while maintaining data consistency.

## Problem Statement
Managing task information across multiple systems manually can lead to duplicate work, inconsistent records, and synchronization errors. This project automates the synchronization process to ensure both systems always reflect the latest updates.

## Features
- Two-way synchronization between JSON and Google Sheets
- Google Sheets API integration
- Automatic field mapping
- Data validation
- Conflict detection
- Error handling and logging
- Configurable synchronization workflow

## Tech Stack
- Python
- Google Sheets API
- JSON
- Git

## Architecture

```
Local JSON Task Tracker
        │
        ▼
Synchronization Engine (Python)
        │
        ├── Field Mapping
        ├── Validation
        ├── Conflict Detection
        └── Error Handling
        │
        ▼
Google Sheets API
        │
        ▼
Google Sheets
```

## Installation

```bash
git clone https://github.com/karthikeyan3108/automation-two-way-sync-karthikeyan.git

cd automation-two-way-sync-karthikeyan

pip install -r requirements.txt
```

## Run the Project

```bash
python run_sync.py
```

## Project Workflow
1. Read task data from the local JSON file.
2. Fetch the latest records from Google Sheets.
3. Compare both datasets.
4. Detect new or modified records.
5. Synchronize changes from JSON to Google Sheets and from Google Sheets back to the local JSON file.
6. Validate data and handle API errors gracefully.

## Challenges
The biggest challenge was maintaining data consistency when records changed in both systems. I designed synchronization logic to correctly map fields, identify updates, prevent duplicate records, and handle API failures without interrupting the workflow. This improved the reliability of the automation and reduced the need for manual intervention.

## Key Learnings

- Built a reliable API integration using the Google Sheets API.
- Designed a two-way synchronization workflow between local and cloud data sources.
- Implemented validation and error handling to improve reliability.
- Gained hands-on experience with automation workflows and external APIs.
- Learned the importance of maintaining data consistency across multiple systems.

## Future Improvements
- Incremental synchronization
- Scheduled execution
- Conflict resolution strategies
- Web dashboard for monitoring synchronization status
