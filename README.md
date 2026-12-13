# Student Notes Security

A Django-based student notes application created for the Cyber Security Base course project. The application intentionally contains five security flaws (OWASP Top 10 **2021** list, plus CSRF, which the course allows). Each flaw is **active** in the code and its fix is **commented out** next to it.

## Features

- Register, log in and log out
- Add personal notes
- Search your own notes
- View a single note at `/note/<id>/`

## Technologies

Python, Django, SQLite, HTML, Git

## How to run

Requirements: Python 3.10 or newer.

```
git clone https://github.com/miltsii/student-notes-security.git
cd student-notes-security
pip install django
python manage.py migrate
python manage.py runserver
```

Then open http://localhost:8000/ and register two users (e.g. `usera` and `userb`) to test the flaws.

Notes for different systems:

- **Windows:** if `python` does not work, use `py` instead (`py manage.py runserver`).
- **macOS / Linux:** use `python3` and `pip3` if `python` and `pip` are not found.

## Security flaws

Every flaw can be found by searching the code for its label, e.g. `FLAW 1`. The fix is in the comment directly below or above the vulnerable code. To apply a fix: comment out the vulnerable code and uncomment the fix as described in the comments.

| # | Flaw | OWASP 2021 category | File |
|---|------|---------------------|------|
| 1 | SQL injection | A03 – Injection | `notes/views.py` (`home`) |
| 2 | Missing ownership check on notes | A01 – Broken Access Control | `notes/views.py` (`note_detail`) |
| 3 | Debug mode enabled | A05 – Security Misconfiguration | `student_notes/settings.py` |
| 4 | Weak password policy | A07 – Identification and Authentication Failures | `student_notes/settings.py` |
| 5 | CSRF protection disabled | CSRF (not in the 2021 list, allowed by the course) | `notes/views.py` (`add_note`), `templates/notes/home.html` |

### Flaw 1: SQL injection
- **Flaw:** the search builds a raw SQL query from user input.
- **Try it:** search for `' OR 1=1 --` and notes of all users are shown.
- **Fix:** use `Note.objects.filter(owner=request.user, title__icontains=query)`.
- **Screenshots:** `flaw-1-before-1.png`, `flaw-1-after-1.png`

### Flaw 2: Broken access control
- **Flaw:** `/note/<id>/` fetches a note by id without checking its owner.
- **Try it:** as `userb` create a note and check its id, then log in as `usera` and open `/note/<id>/`.
- **Fix:** `get_object_or_404(Note, id=note_id, owner=request.user)`.
- **Screenshots:** `flaw-2-before-1.png`, `flaw-2-after-1.png`

### Flaw 3: Security misconfiguration
- **Flaw:** `DEBUG = True` shows detailed error pages with source code and settings.
- **Try it:** open `/debug-error/`.
- **Fix:** set `DEBUG = False`.
- **Screenshots:** `flaw-3-before-1.png`, `flaw-3-after-1.png`

### Flaw 4: Weak password policy
- **Flaw:** `AUTH_PASSWORD_VALIDATORS = []` disables all password checks.
- **Try it:** register with the password `1234`.
- **Fix:** enable Django's four password validators (listed in the comment in `settings.py`).
- **Screenshots:** `flaw-4-before-1.png`, `flaw-4-after-1.png`

### Flaw 5: Cross-site request forgery
- **Flaw:** `add_note` is marked `@csrf_exempt` and the add-note form has no CSRF token.
- **Try it:** while logged in, open a page on another origin that submits a hidden POST form to `http://localhost:8000/add/`. A note called "HACKED" is created. An example attack page is in `csrf-demo/attack.html`. Serve it with `python -m http.server 8001` and open `http://localhost:8001/attack.html`.
- **Fix:** remove `@csrf_exempt` and add `{% csrf_token %}` to the form.
- **Screenshots:** `flaw-5-before-1.png`, `flaw-5-after-1.png`

## Screenshots

All screenshots are in the `screenshots/` directory and are named `flaw-N-before-1.png` and `flaw-N-after-1.png`.

## Disclaimer

This application is intentionally vulnerable and made for educational purposes only. Do not deploy it.
