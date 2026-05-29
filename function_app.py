import azure.functions as func
import requests
import json
import logging
import os

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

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
    from_currency = body.get("from")
    to_currency = body.get("to")

    if not amount or not from_currency or not to_currency:
        return func.HttpResponse(
            json.dumps({"error": "Fields 'amount', 'from' and 'to' are required"}),
            status_code=400,
            mimetype="application/json"
        )

    api_key = os.environ.get("EXCHANGE_RATE_API_KEY")
    url = f"https://v6.exchangerate-api.com/v6/{api_key}/pair/{from_currency}/{to_currency}/{amount}"

    api_response = requests.get(url)
    data = api_response.json()

    if data.get("result") != "success":
        return func.HttpResponse(
            json.dumps({"error": data.get("error-type", "Failed to fetch exchange rate")}),
            status_code=502,
            mimetype="application/json"
        )

    result = {
        "amount": amount,
        "from": from_currency.upper(),
        "to": to_currency.upper(),
        "rate": data["conversion_rate"],
        "converted": data["conversion_result"]
    }

    return func.HttpResponse(
        json.dumps(result),
        status_code=200,
        mimetype="application/json"
    )
