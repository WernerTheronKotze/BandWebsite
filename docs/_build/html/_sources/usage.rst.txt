Usage
=====

Running the site locally
------------------------
1. Create and activate a virtual environment
2. Install dependencies:
   ``pip install -r requirements.txt``
3. Apply migrations and run the server:
   ``python manage.py migrate && python manage.py runserver``

Populating sample data
----------------------
Run the data population script:

.. code-block:: bash

   python populate_data.py

Key pages
---------
- Home: ``/``
- Discography: ``/discography/``
- Tour dates: ``/tour-dates/``
- Login/Register/Profile: ``/login/``, ``/register/``, ``/profile/``
