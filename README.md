# GST Service

A Django-based microservice to fetch and cache GST (Goods and Services Tax) compliance details using the Sandbox API.

## Features

- **GSTIN Search**: Retrieve public compliance details for any valid GSTIN.
- **Caching**: Implements 23-hour caching for auth tokens to minimize external API calls.
- **Rate Limiting**: Limits users to 5 searches per minute to prevent abuse.
- **Secure Configuration**: Uses environment variables for API credentials.

## Tech Stack

- **Framework**: Django 6.0.1
- **Language**: Python 3.x
- **Services**: Sandbox API (https://sandbox.co.in)
- **Key Libraries**:
  - `requests`: For external API calls
  - `python-decouple`: For environment configuration
  - `django-ratelimit`: For API rate limiting

## Prerequisites

- Python 3.10+
- A [Sandbox](https://sandbox.co.in) account with API credentials.

## Installation

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd gst
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # Linux/macOS
   source .venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install django requests python-decouple django-ratelimit
   ```

4. **Environment Setup**
   Create a `.env` file in the project root with your Sandbox credentials:

   ```env
   SANDBOX_API_KEY=your_api_key_here
   SANDBOX_API_SECRET=your_api_secret_here
   ```

5. **Apply Migrations**
   ```bash
   python manage.py migrate
   ```

## Running the Application

Start the development server:

```bash
python manage.py runserver
```

The server will start at `http://127.0.0.1:8000/`.

## API Documentation

### Search GSTIN

**Endpoint**
`GET /api/gst-search/`

**Parameters**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `gstin` | string | Yes | The 15-character GSTING number to search. |

**Example Request**

```bash
curl "http://127.0.0.1:8000/api/gst-search/?gstin=07AAAAA1234A1Z5"
```

**Success Response (JSON)**

```json
{
  "data": {
    "gstin": "07AAAAA1234A1Z5",
    "tradeNam": "Legal Name",
    "status": "Active",
    ...
  }
}
```

**Error Responses**

- `400 Bad Request`: Invalid GSTIN length.
- `500 Internal Server Error`: External API failure or authentication error.
- `403 Forbidden`: Rate limit exceeded.
