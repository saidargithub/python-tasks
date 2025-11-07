# IBPS Job Scraper and Django API

This project contains a Python script to scrape job listings from the IBPS website and a Django REST API for user authentication.

## Setup

1.  **Clone the repository:**

    ```bash
    git clone <repository_url>
    ```

2.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the web scraper:**

    ```bash
    python ibps_scraper.py
    ```

4.  **Run the Django API:**

    ```bash
    cd ibps_api
    python manage.py migrate
    python manage.py runserver
    ```

## API Endpoints

*   `POST /api/register/`: Register a new user.
*   `POST /api/login/`: Log in and receive a JWT token.

## Postman Collection

Import the `ibps_api.postman_collection.json` file into Postman to test the API endpoints.