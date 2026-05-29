import azure.functions as func
import requests
import json
import logging
import os

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

SUPPORTED_CURRENCIES = [
    "USD", "BRL", "EUR", "GBP", "JPY", "CAD", "AUD", "CHF", "CNY", "ARS"
]

@app.route(route="convert")
def currency_converter(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("Currency converter function triggered.")

    try:
        body = req.get_json()
    except ValueError:
        return func.HttpResponse(
            json.dumps({"error": "Invalid JSON body"}),
            status_code=400,
            mimetype="application/json"
        )

    amount = body.get("amount")
    from_currency = str(body.get("from", "")).upper()
    to_currency = str(body.get("to", "")).upper()

    if not amount or not from_currency or not to_currency:
        return func.HttpResponse(
            json.dumps({"error": "Fields 'amount', 'from' and 'to' are required"}),
            status_code=400,
            mimetype="application/json"
        )

    if not isinstance(amount, (int, float)) or amount <= 0:
        return func.HttpResponse(
            json.dumps({"error": "'amount' must be a positive number"}),
            status_code=400,
            mimetype="application/json"
        )

    if from_currency not in SUPPORTED_CURRENCIES:
        return func.HttpResponse(
            json.dumps({"error": f"Currency '{from_currency}' is not supported"}),
            status_code=400,
            mimetype="application/json"
        )

    if to_currency not in SUPPORTED_CURRENCIES:
        return func.HttpResponse(
            json.dumps({"error": f"Currency '{to_currency}' is not supported"}),
            status_code=400,
            mimetype="application/json"
        )

    if from_currency == to_currency:
        return func.HttpResponse(
            json.dumps({"error": "'from' and 'to' currencies must be different"}),
            status_code=400,
            mimetype="application/json"
        )

    try:
        api_key = os.environ.get("EXCHANGE_RATE_API_KEY")
        url = f"https://v6.exchangerate-api.com/v6/{api_key}/pair/{from_currency}/{to_currency}/{amount}"

        api_response = requests.get(url, timeout=5)
        data = api_response.json()

        if data.get("result") != "success":
            return func.HttpResponse(
                json.dumps({"error": data.get("error-type", "Failed to fetch exchange rate")}),
                status_code=502,
                mimetype="application/json"
            )

        result = {
            "amount": amount,
            "from": from_currency,
            "to": to_currency,
            "rate": data["conversion_rate"],
            "converted": data["conversion_result"]
        }

        return func.HttpResponse(
            json.dumps(result),
            status_code=200,
            mimetype="application/json"
        )

    except requests.Timeout:
        return func.HttpResponse(
            json.dumps({"error": "Exchange rate service timed out"}),
            status_code=504,
            mimetype="application/json"
        )

    except Exception as e:
        logging.error(f"Unexpected error: {str(e)}")
        return func.HttpResponse(
            json.dumps({"error": "An unexpected error occurred"}),
            status_code=500,
            mimetype="application/json"
        )
