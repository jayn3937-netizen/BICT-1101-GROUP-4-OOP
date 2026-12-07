# MediCore Hospital Management System

**PROG211 Object-Oriented Programming 1 - Group Project (Health domain: Patient Record System)**
Python OOP application with a **PostgreSQL** database and a **PyQt6** GUI, following
**Digital Public Goods (DPG)** standards. The interface is a faithful desktop port of the
"MediCore Hospital Management" Figma Make design (navy sidebar, teal accent, dashboard,
patients, appointments, staff and reports pages).

## Features
- Secure administrator sign-in (PBKDF2-SHA256 hashed passwords, 5-attempt limit)
- Dashboard: live statistics, today's appointments, department activity, recent patients
- Full CRUD for **patients**, **clinicians (staff)** and **appointments** through forms and tables
- Appointment workflow (scheduled -> checked-in -> in-progress -> completed / cancelled)
- Double-booking prevention (application rule **and** a PostgreSQL unique index)
- Search, status/department filters, keyboard shortcuts, CSV export

## Project structure
```
main.py                  GUI entry point
setup_db.py              creates tables, first admin, optional sample data
demo_console.py          console demo of the OOP concepts (no DB/GUI needed)
sql/schema.sql           PostgreSQL schema
medicore/models/         Entity (ABC), Person, Patient, Clinician, Appointment, AdminUser, Schedulable
medicore/data/           Registry (dict/list structures), Database (psycopg2), repositories
medicore/services/       HospitalService - business rules
medicore/ui/             PyQt6 theme, widgets, dialogs, pages, main window
tests/                   16 unit tests (no database required)
```

## Installation
1. Install Python 3.10+ and PostgreSQL 13+.
2. Create the database:  `createdb medicore`  (or use pgAdmin).
3. Install dependencies:
   ```bash
   python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
4. Configure: copy `.env.example` to `.env` and set the database password.
5. Initialise: `python setup_db.py --seed` (choose an admin password when asked).
6. Run: `python main.py`

## Example usage
**Sign in** with username `admin` and the password chosen in step 5.

| Action | Input | Output |
|---|---|---|
| New patient | Name `Fatmata Kamara`, Female, DOB `14 Mar 1991`, Phone `+232 76 123456` | Row `PT-00009` appears in *Patients*; dashboard "Total patients" increases |
| Book appointment | Patient `Fatmata Kamara`, Clinician `Dr. Hawa Barrie`, tomorrow 10:00 | Row `AP-0000x`, status *Scheduled* |
| Double booking | Same clinician, same time | Dialog error: "Dr. Hawa Barrie is already booked at ..." |
| Update status | Select row -> *Update status* -> *Checked In* | Amber badge; only legal next steps offered |
| Invalid phone | Phone `abc` | "Phone must contain digits only ..." |

Console demo of the OOP layer: `python demo_console.py`. Tests: `python -m unittest discover -s tests -t .`

## OOP concepts and where they live
| Task | Concept | Location |
|---|---|---|
| 2 | Classes, objects, instance / class / static methods | `models/*.py` (`from_row`, `objects_created`, `next_number`, `hash_password`) |
| 3 | Lists, dicts, tuples; add/update/delete/display | `data/registry.py`, `Patient.GENDERS` tuples, `EmergencyContact` NamedTuple |
| 4 | Private attributes, getters, setters, `@property` | `Person`, `Patient`, `Appointment`, ... |
| 5 | Single, multiple, hierarchical inheritance; overriding; `super()` | `Person -> Patient/Clinician/AdminUser`; `Patient(Schedulable, Person)` |
| 6 | Abstract base class, polymorphism | `Entity` (`to_row`, `summary`, `from_row`), `BaseRepository` |
| 7 | PostgreSQL via psycopg2 | `data/database.py`, `data/repositories.py`, `sql/schema.sql` |

## Alignment with Digital Public Goods standards
1. **Open licence** - MIT (`LICENSE`); all dependencies are open source (PyQt6 GPL/commercial, psycopg2 LGPL, PostgreSQL).
2. **Open standards and data** - PostgreSQL/SQL, ISO dates, CSV export so data can leave the system (non-proprietary, no lock-in).
3. **Documentation** - this README, inline docstrings, SQL schema, group report.
4. **Privacy and security by design** - no credentials in source (`.env`), hashed passwords, parameterised SQL (no injection), generic login errors, admin-only access, data minimisation (only fields needed for care).
5. **Do no harm / accessibility** - keyboard shortcuts and tab order, accessible names and tooltips, high-contrast text, status shown with text (not colour alone), confirmation before destructive actions.
6. **Adaptability** - layered architecture and repository interfaces; sample data is clearly separated and optional; configuration by environment variables.
7. **Do-no-harm to users** - validated input, workflow rules and database constraints prevent invalid clinical data.

## Notes
- Design source: Figma Make export `Hospital_Management_System` (Next.js/Payload). Collections `patients`, `clinicians`, `appointments` and `admins` map one-to-one to the tables.
- Bed occupancy uses `MEDICORE_TOTAL_BEDS` (default 20) and the real number of admitted patients.
- Sample data is fictional. Do not store real patient data without proper legal and security review.
