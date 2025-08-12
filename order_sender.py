import requests


def send_order_to_api(order_data: dict) -> dict:
    """
    Sends an order to the external API and gives the API response back
    """
    try:
        response = requests.post("https://api/example.com/orders", json=order_data)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        return {"status": "error", "message": str(e)}
