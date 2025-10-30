@echo off
echo Starting The Electric Dreamers Band Website...
echo.
echo This will start the Django development server.
echo The website will be available at: http://127.0.0.1:8000/
echo The admin panel will be at: http://127.0.0.1:8000/admin/
echo.
echo Press Ctrl+C to stop the server when you're done.
echo.
python manage.py runserver
pause
