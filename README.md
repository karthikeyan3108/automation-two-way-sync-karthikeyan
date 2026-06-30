# Automation Two-Way Sync

## Overview
This project automates two-way synchronization between a local JSON-based Task Tracker and Google Sheets using Python and the Google Sheets API. It eliminates manual updates by keeping both systems synchronized in near real time while maintaining data consistency.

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

## Project Workflow
1. Read task data from the local JSON file.
2. Fetch the latest records from Google Sheets.
3. Compare both datasets.
4. Detect new or modified records.
5. Synchronize updates in both directions.
6. Validate data and handle API errors gracefully.

## Challenges
The biggest challenge was maintaining data consistency when records changed in both systems. I designed synchronization logic to correctly map fields, identify updates, prevent duplicate records, and handle API failures without interrupting the workflow. This improved the reliability of the automation and reduced the need for manual intervention.

## Future Improvements
- Incremental synchronization
- Scheduled execution
- Conflict resolution strategies
- Web dashboard for monitoring synchronization status
