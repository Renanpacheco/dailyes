
import requests
from config import TOKEN


def enviar_mensagem(chat_id, mensagem):
    """
    Envia uma mensagem para uma conversa do Telegram.
    """

    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    dados = {
        "chat_id": chat_id,
        "text": mensagem
    }

    try:
        resposta = requests.post(
            url,
            json=dados,
            timeout=15
        )

        resposta.raise_for_status()

        resultado = resposta.json()

        if not resultado.get("ok"):
            print("Erro: o Telegram não confirmou o envio.")
            return False

        print("Mensagem enviada com sucesso!")
        return True

    except requests.exceptions.Timeout:
        print("Erro: tempo limite ao conectar com o Telegram.")

    except requests.exceptions.HTTPError as erro:
        print(f"Erro HTTP ao enviar mensagem: {erro}")

    except requests.exceptions.RequestException as erro:
        print(f"Erro de conexão com o Telegram: {erro}")

    except ValueError as erro:
        print(f"Erro ao interpretar a resposta do Telegram: {erro}")

    return False


if __name__ == "__main__":
    from config import CHAT_ID

    mensagem_teste = (
        "Olá! 👋\n\n"
        "Este é o primeiro teste do Daily Tech Briefing.\n"
        "A integração com o Telegram está funcionando!"
    )

    enviar_mensagem(CHAT_ID, mensagem_teste)
