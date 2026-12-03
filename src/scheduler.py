
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger

from main import main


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
            minute=16,
            timezone="America/Sao_Paulo"
        ),
        id="daily_tech_briefing",
        name="Envio diário do Daily Tech Briefing",
        max_instances=1,
        coalesce=True
    )

    print("=" * 55)
    print("       DAILY TECH BRIEFING - AGENDADOR")
    print("=" * 55)
    print("Agendamento configurado com sucesso!")
    print("Próxima execução diária: 09:00")
    print("Fuso horário: America/Sao_Paulo")
    print("\nMantenha este programa em execução.")
    print("Pressione CTRL + C para encerrar.")
    print("=" * 55)

    try:
        agendador.start()

    except (KeyboardInterrupt, SystemExit):
        print("\nAgendador encerrado.")


if __name__ == "__main__":
    iniciar_agendador()
