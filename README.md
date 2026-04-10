# Gender Classification API (Django + DRF)

## Overview

This project is a Django REST API that classifies a given name by gender using the Genderize.io API. The response is processed to include confidence evaluation, structured formatting, and proper error handling.

---

## Features

* GET endpoint `/api/classify`
* Integration with external Genderize API
* Custom response formatting
* Confidence scoring logic
* Input validation and error handling
* Edge case handling for unknown names
* CORS enabled for public access
* Caching for performance
* Rate limiting for abuse protection


---

## Live API

Base URL:

```
https://your-api-url.com/
```

---

## Request

### Endpoint:

```
GET /api/classify?name=<name>
```

### Example:

```
/api/classify?name=John
```

---

## Response

### Success Response

```json
{
  "status": "success",
  "data": {
    "name": "John",
    "gender": "male",
    "probability": 0.99,
    "sample_size": 1234,
    "is_confident": true,
    "processed_at": "2026-04-10T12:00:00Z"
  }
}
```

---

## Error Responses

### Missing or Empty Name (400)

```json
{
  "status": "error",
  "message": "Name query parameter is required"
}
```

### Invalid Input (422)

```json
{
  "status": "error",
  "message": "Name must be a string"
}
```

### No Prediction Available (400)

```json
{
  "status": "error",
  "message": "No prediction available for the provided name"
}
```

### External API Error (502)

```json
{
  "status": "error",
  "message": "External API error"
}
```

### Rate Limit Exceeded (429)
```json
{
  "detail": "Request was throttled. Expected available in 60 seconds."
}
```

---

## Processing Logic

* Extracts:

  * `gender`
  * `probability`
  * `count` -> renamed to `sample_size`

* Computes:

```
is_confident = probability >= 0.7 AND sample_size >= 100
```

* Generates:

  * `processed_at` (UTC, ISO 8601 format)

  ### Example
  ```
  2026-04-10T12:00:00Z
  ```

---

## Setup Instructions

### 1. Clone the repository

```
git clone https://github.com/debazz4/genderize-api.git
cd gender-classifier-api
```

### 2. Create virtual environment

```
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

### 4. Run server

```
python manage.py runserver
```

---

## CORS

CORS is enabled to allow access from any origin:

```
Access-Control-Allow-Origin: *
```

---

## Rate Limiting
Prevents abuse and overload
* Limits:
```
30 requests/min
```

## Tech Stack

* Django
* Django REST Framework
* Requests (HTTP client)
* Genderize API

---

## Evaluation Coverage

This project satisfies:

* Endpoint availability
* Query parameter handling
* External API integration
* Data processing and transformation
* Confidence logic implementation
* Error and edge case handling
* Proper response structure

---

## Project Structure
project/
│
├── app/
│   ├── views.py
│   ├── serializers.py
│   ├── throttles.py
│
├── core/
│   ├── settings.py
│   ├── urls.py
│
└── requirements.txt

## Author

Adebola Ajewole 

---
