# Currency Converter Function

An Azure Function that converts currency values using real-time exchange rates.

## Technologies

- Python 3.11
- Azure Functions v4
- ExchangeRate-API

## Getting Started

### Prerequisites
- Python 3.11
- Azure Functions Core Tools v4
- ExchangeRate-API key (free at [exchangerate-api.com](https://www.exchangerate-api.com/))

### Setup

1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Add your API key to `local.settings.json`:
```json
{
  "IsEncrypted": false,
  "Values": {
    "AzureWebJobsStorage": "",
    "FUNCTIONS_WORKER_RUNTIME": "python",
    "EXCHANGE_RATE_API_KEY": "your_api_key_here"
  }
}
```

4. Start the function:
```bash
func start
```

The function will be available at `http://localhost:7071/api/convert`

## Endpoint

### Convert currency
```
POST /api/convert
```

**Request body:**
```json
{
  "amount": 100,
  "from": "USD",
  "to": "BRL"
}
```

**Response `200 OK`:**
```json
{
  "amount": 100,
  "from": "USD",
  "to": "BRL",
  "rate": 5.0538,
  "converted": 505.38
}
```

## Supported Currencies

| Code | Currency |
|------|----------|
| USD | US Dollar |
| BRL | Brazilian Real |
| EUR | Euro |
| GBP | British Pound |
| JPY | Japanese Yen |
| CAD | Canadian Dollar |
| AUD | Australian Dollar |
| CHF | Swiss Franc |
| CNY | Chinese Yuan |
| ARS | Argentine Peso |

## Error Responses

| Status | Scenario |
|--------|----------|
| `400` | Missing fields, invalid amount, unsupported or equal currencies |
| `502` | Exchange rate API error |
| `504` | Exchange rate API timeout |
| `500` | Unexpected error |
