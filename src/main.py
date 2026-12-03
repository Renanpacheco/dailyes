
from weather import buscar_previsao, exibir_previsao
from news_ai import buscar_noticias_ia, exibir_noticias_ia
from news_games import buscar_noticias_games, exibir_noticias_games
from logger_config import logger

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
    logger.info("Iniciando Daily Tech Briefing.")

    try:
        print("\n")
        print("=" * 55)
        print("          DAILY TECH BRIEFING")
        print("=" * 55)

        logger.info("Consultando previsão do tempo.")
        previsao = buscar_previsao()
        exibir_previsao(previsao)

        if previsao:
            logger.info("Previsão do tempo obtida com sucesso.")
        else:
            logger.warning("Não foi possível obter a previsão do tempo.")

        logger.info("Consultando notícias de inteligência artificial.")
        noticias_ia = buscar_noticias_ia()
        exibir_noticias_ia(noticias_ia)

        logger.info("Notícias de IA encontradas: %s", len(noticias_ia))

        logger.info("Consultando notícias de desenvolvimento de jogos.")
        noticias_games = buscar_noticias_games()
        exibir_noticias_games(noticias_games)

        logger.info(
            "Notícias de desenvolvimento de jogos encontradas: %s",
            len(noticias_games)
        )

        logger.info("Montando mensagem para o Telegram.")
        mensagem = montar_mensagem(
            previsao,
            noticias_ia,
            noticias_games
        )

        logger.info("Enviando resumo para o Telegram.")
        enviado = enviar_mensagem(CHAT_ID, mensagem)

        if enviado:
            logger.info("Resumo enviado com sucesso.")
        else:
            logger.error("Falha ao enviar o resumo para o Telegram.")

        print("\n")
        print("=" * 55)
        print("       DAILY TECH BRIEFING FINALIZADO!")
        print("=" * 55)

    except Exception:
        logger.exception("Erro inesperado durante a execução do briefing.")

    finally:
        logger.info("Execução do Daily Tech Briefing encerrada.")



if __name__ == "__main__":
    main()
