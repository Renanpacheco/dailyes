
import requests


def buscar_previsao():
    """
    Consulta a previsão do tempo para Pelotas/RS
    utilizando a API Open-Meteo.
    """

    url = "https://api.open-meteo.com/v1/forecast"

    parametros = {
        "latitude": -31.7654,
        "longitude": -52.3376,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "precipitation",
            "weather_code"
        ],
        "daily": [
            "temperature_2m_max",
            "temperature_2m_min",
            "precipitation_probability_max",
            "weather_code"
        ],
        "timezone": "America/Sao_Paulo",
        "forecast_days": 1
    }

    try:
        resposta = requests.get(
            url,
            params=parametros,
            timeout=15
        )

        resposta.raise_for_status()

        dados = resposta.json()

        if "current" not in dados or "daily" not in dados:
            raise ValueError("Resposta da API incompleta.")

        return dados

    except requests.exceptions.Timeout:
        print("Erro: a API demorou muito para responder.")

    except requests.exceptions.HTTPError as erro:
        print(f"Erro HTTP: {erro}")

    except requests.exceptions.RequestException as erro:
        print(f"Erro de conexão: {erro}")

    except ValueError as erro:
        print(f"Erro nos dados recebidos: {erro}")

    return None


def exibir_previsao(dados):
    """Exibe os dados meteorológicos de forma organizada."""

    if dados is None:
        print("Não foi possível obter a previsão.")
        return

    atual = dados["current"]
    diaria = dados["daily"]

    print("\n===== DAILY TECH BRIEFING =====")
    print("PREVISÃO DO TEMPO - PELOTAS/RS")
    print("===============================")

    print(f"Data: {atual['time']}")
    print(f"Temperatura: {atual['temperature_2m']} °C")
    print(f"Sensação térmica: {atual['apparent_temperature']} °C")
    print(f"Umidade: {atual['relative_humidity_2m']}%")
    print(f"Precipitação atual: {atual['precipitation']} mm")

    print("\n--- PREVISÃO DO DIA ---")
    print(f"Máxima: {diaria['temperature_2m_max'][0]} °C")
    print(f"Mínima: {diaria['temperature_2m_min'][0]} °C")
    print(
        f"Probabilidade de chuva: "
        f"{diaria['precipitation_probability_max'][0]}%"
    )

    print("===============================")


if __name__ == "__main__":
    previsao = buscar_previsao()
    exibir_previsao(previsao)
