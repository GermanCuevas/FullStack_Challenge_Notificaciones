source .venv/bin/activate

fastapi dev app/main.py


sqlite3 -header -column test.db "SELECT * FROM users;"