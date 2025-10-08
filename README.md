Sticky Notes - Django scaffold for HyperionDev submission

Setup:
1. python -m venv venv
2. source venv/bin/activate   # Windows: venv\Scripts\activate
3. pip install -r requirements.txt
4. python manage.py migrate
5. python manage.py createsuperuser   # optional to use admin
6. python manage.py runserver
7. Open http://127.0.0.1:8000/

Packaging for submission:
- Ensure manage.py is in the root of your submitted folder.
- Exclude venv/ when zipping.
- Example zip (Linux/macOS): zip -r sticky_notes_submission.zip . -x "venv/*"
