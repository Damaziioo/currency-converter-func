import azure.functions as func
import requests
import json
import logging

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

    if not all([amount, from_currency, to_currency]):
        return func.HttpResponse(
            json.dumps({"error": "Fields 'amount', 'from' and 'to' are required"}),
            status_code=400,
            mimetype="application/json"
        )

    return func.HttpResponse(
        json.dumps({"message": "Function is working!"}),
        status_code=200,
        mimetype="application/json"
    )
