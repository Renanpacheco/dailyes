
from weather import buscar_previsao, exibir_previsao
from news_ai import buscar_noticias_ia, exibir_noticias_ia
from news_games import buscar_noticias_games, exibir_noticias_games

from telegram_bot import enviar_mensagem
from config import CHAT_ID


def montar_mensagem(previsao, noticias_ia, noticias_games):
    """Monta o resumo diário que será enviado ao Telegram."""

    mensagem = "🌐 DAILY TECH BRIEFING\n"
    mensagem += "Seu resumo diário de informações\n"
    mensagem += "=" * 30 + "\n\n"

    # Previsão do tempo
    mensagem += "🌤️ PREVISÃO DO TEMPO - PELOTAS\n"

    if previsao:
        atual = previsao.get("current", {})
        diaria = previsao.get("daily", {})

        mensagem += (
            f"Temperatura: {atual.get('temperature_2m', 'N/D')} °C\n"
            f"Sensação térmica: {atual.get('apparent_temperature', 'N/D')} °C\n"
            f"Umidade: {atual.get('relative_humidity_2m', 'N/D')}%\n"
            f"Máxima: {diaria.get('temperature_2m_max', ['N/D'])[0]} °C\n"
            f"Mínima: {diaria.get('temperature_2m_min', ['N/D'])[0]} °C\n"
            f"Probabilidade de chuva: "
            f"{diaria.get('precipitation_probability_max', ['N/D'])[0]}%\n"
        )
    else:
        mensagem += "Não foi possível consultar a previsão do tempo.\n"

    # Notícias sobre IA
    mensagem += "\n🤖 NOTÍCIAS SOBRE INTELIGÊNCIA ARTIFICIAL\n"

    if noticias_ia:
        for noticia in noticias_ia[:5]:
            mensagem += f"\n• {noticia['titulo']}\n"
            mensagem += f"{noticia['link']}\n"
    else:
        mensagem += "Nenhuma notícia disponível no momento.\n"

    # Notícias sobre desenvolvimento de jogos
    mensagem += "\n🎮 NOTÍCIAS SOBRE DESENVOLVIMENTO DE JOGOS\n"

    if noticias_games:
        for noticia in noticias_games[:5]:
            mensagem += f"\n• {noticia['titulo']}\n"
            mensagem += f"{noticia['link']}\n"
    else:
        mensagem += "Nenhuma notícia disponível no momento.\n"

    mensagem += "\n\nEnviado automaticamente pelo Daily Tech Briefing."

    return mensagem


def main():
    print("\n")
    print("=" * 55)
    print("          DAILY TECH BRIEFING")
    print("=" * 55)

    print("\n[1/3] Consultando previsão do tempo...")
    previsao = buscar_previsao()
    exibir_previsao(previsao)

    print("\n[2/3] Consultando notícias de IA...")
    noticias_ia = buscar_noticias_ia()
    exibir_noticias_ia(noticias_ia)

    print("\n[3/3] Consultando notícias de desenvolvimento de jogos...")
    noticias_games = buscar_noticias_games()
    exibir_noticias_games(noticias_games)

    print("\nMontando resumo para o Telegram...")
    mensagem = montar_mensagem(previsao, noticias_ia, noticias_games)

    print("Enviando resumo para o Telegram...")
    enviar_mensagem(CHAT_ID, mensagem)

    print("\n")
    print("=" * 55)
    print("       DAILY TECH BRIEFING FINALIZADO!")
    print("=" * 55)


if __name__ == "__main__":
    main()
