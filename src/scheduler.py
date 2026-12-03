
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger

from main import main
from logger_config import logger


def iniciar_agendador():
    """
    Executa o Daily Tech Briefing todos os dias às 08:00.
    """

    agendador = BlockingScheduler(
        timezone="America/Sao_Paulo"
    )

    agendador.add_job(
        main,
        trigger=CronTrigger(
            hour=13,
            minute=33,
            timezone="America/Sao_Paulo"
        ),
        id="daily_tech_briefing",
        name="Envio diário do Daily Tech Briefing",
        max_instances=1,
        coalesce=True
    )

    logger.info("Agendador iniciado.")
    logger.info("Execução programada diariamente às 08:00.")
    logger.info("Fuso horário: America/Sao_Paulo.")

    try:
        agendador.start()

    except (KeyboardInterrupt, SystemExit):
        logger.info("Agendador encerrado pelo usuário.")

    except Exception:
        logger.exception("Erro inesperado no agendador.")

    finally:
        if agendador.running:
            agendador.shutdown()
        logger.info("Programa do agendador finalizado.")


if __name__ == "__main__":
    iniciar_agendador()
