# Airline Ticket Reservation System

A Class 12 Informatics Practices project for the RBSE Practical Examination (2025–26). The project is a menu-driven airline reservation program written in Python and connected to MySQL.

## Original source code

`main.py` is a transcription of the Python coding section in the submitted project report (PDF pages 22–34). The source has intentionally **not been corrected, rewritten, optimized, or enhanced**. The same extracted source is also kept in `source/original_source_code.txt`, and the original report is included at `docs/original-project-report.pdf` for reference.

Because the source was copied from a PDF, its original typography and page line breaks may be visible in the transcription. In particular, typographic quotation marks shown in the report have been preserved rather than silently changed. This means the file may not run as valid Python without future corrections; that is part of keeping this repository faithful to the submitted source.

## Features described in the project report

- View available flights
- Book tickets
- Cancel a booking
- Print ticket details
- Check ticket status

## Requirements

- Python 3
- MySQL Server
- `mysql-connector-python`

Install the connector with:

```bash
pip install -r requirements.txt
```

## Database setup

The original program connects to a MySQL database named `flight_reservation`. **Before running the program, the database must be created manually in MySQL.** The original source code does not create the database automatically, and this repository deliberately does not change that behavior.

The connection settings and table structure are documented in the original project report. Refer to `docs/original-project-report.pdf` for the submitted database details and table-structure pages.

## Limitation noticed and future improvement

While working on this project, I noticed one mistake in my implementation: the database has to be created manually before running the program. Ideally, the program itself should create the database automatically.

I understand that this could have been handled through the code. I have kept the original implementation unchanged in this project, but I have learned from this limitation. In my future projects, I will try to make database creation and initialization automatic through the program itself.

## Important note

This repository preserves the source as presented in the original report. It is an archival/GitHub organization of the submitted project, not a corrected or tested software release. No claim is made that the original source runs without changes.


## SQL source code

The original SQL statements are included in [`sql/source.sql`](sql/source.sql). Run them manually in MySQL to create the database and tables before running the Python program. The project report shows these statements as screenshots on pages 20–21. See [`sql/README.md`](sql/README.md) for details.
