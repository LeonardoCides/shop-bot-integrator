import mercadopago
import os
from dotenv import load_dotenv

load_dotenv()
sdk = mercadopago.SDK(os.getenv('MP_ACCESS_TOKEN'))

def gerar_link_mp(titulo, preco):
    preference_data = {
        "items": [{"title": titulo, "quantity": 1, "unit_price": preco, "currency_id": "BRL"}],
        "payment_methods": {"excluded_payment_types": [{"id": "ticket"}], "installments": 1}
    }
    result = sdk.preference().create(preference_data)
    # Retornamos o link e o ID da preferência (para salvar no banco)
    return result["response"]["init_point"], result["response"]["id"]