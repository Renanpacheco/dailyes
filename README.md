# 🌐 Daily Tech Briefing

> Automação diária de informações sobre clima, inteligência artificial e desenvolvimento de jogos, com envio de um resumo personalizado pelo Telegram.

![Python](https://img.shields.io/badge/Python-3.15-blue?logo=python)
![Telegram](https://img.shields.io/badge/Telegram-Bot_API-26A5E4?logo=telegram)
![Automation](https://img.shields.io/badge/Automation-APScheduler-orange)
![Status](https://img.shields.io/badge/Status-Em_desenvolvimento-green)

## 1. Sobre o Projeto e Problema Resolvido

O **Daily Tech Briefing** é uma solução de automação desenvolvida em Python com o objetivo de centralizar informações relevantes do dia a dia em uma única mensagem.

Atualmente, acompanhar diferentes fontes de informação exige acessar diversos sites e plataformas, consultar a previsão do tempo e procurar notícias em diferentes portais. Esse processo consome tempo e dificulta manter uma rotina de atualização.

Para resolver esse problema, foi desenvolvido um sistema que realiza automaticamente:

- Consulta da previsão do tempo de Pelotas/RS.
- Busca de notícias sobre Inteligência Artificial.
- Busca de notícias sobre desenvolvimento de jogos.
- Organização das informações em um resumo.
- Envio automático do conteúdo por meio de um bot do Telegram.

### Ganho prático

A automação reduz a necessidade de consultar manualmente diferentes fontes de informação, reunindo os principais dados em uma única mensagem.

O projeto foi desenvolvido com foco em utilização contínua, podendo ser executado diariamente em um horário programado.

## 2. Arquitetura e Fluxo de Funcionamento

O sistema utiliza Python como mecanismo principal de automação e integra diferentes serviços externos por meio de requisições HTTP.

### Fluxo de funcionamento

1. **Gatilho:** o APScheduler dispara a execução diariamente às 08:00, utilizando o fuso horário `America/Sao_Paulo`.
2. **Consulta meteorológica:** o sistema realiza uma requisição à API Open-Meteo.
3. **Consulta de notícias:** são acessados dois feeds RSS, um sobre inteligência artificial e outro sobre desenvolvimento de jogos.
4. **Processamento:** os dados recebidos são interpretados, validados e organizados.
5. **Montagem:** as informações são reunidas em uma mensagem formatada.
6. **Saída:** a mensagem é enviada ao Telegram por meio da API oficial de bots.
7. **Monitoramento:** os eventos e erros são registrados em arquivos de log.

### Diagrama da arquitetura

```mermaid
flowchart TD
    A["Agendamento diário - 08:00"] --> B["Python / APScheduler"]
    B --> C["Coleta de informações"]

    C --> D["Open-Meteo API"]
    C --> E["MIT News RSS"]
    C --> F["Game Developer RSS"]

    D --> G["Processamento JSON"]
    E --> H["Processamento XML"]
    F --> H

    G --> I["Montagem do resumo"]
    H --> I

    I --> J["Telegram Bot API"]
    J --> K["Mensagem recebida no Telegram"]

    B --> L["Logs de execução"]
    C --> L
    J --> L
```

### Estrutura do projeto

```text
dailyes/
│
├── src/
│   ├── main.py
│   ├── weather.py
│   ├── news_ai.py
│   ├── news_games.py
│   ├── telegram_bot.py
│   ├── config.py
│   ├── scheduler.py
│   └── logger_config.py
│
├── logs/
│   └── daily_briefing.log
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── iniciar_daily_briefing.bat
```

**Responsabilidade dos principais módulos:**

| Arquivo | Responsabilidade |
|---|---|
| `main.py` | Coordena a execução e monta o resumo |
| `weather.py` | Consulta e apresenta a previsão do tempo |
| `news_ai.py` | Busca e processa notícias sobre IA |
| `news_games.py` | Busca e processa notícias sobre jogos |
| `telegram_bot.py` | Realiza o envio das mensagens |
| `config.py` | Carrega e valida as configurações |
| `scheduler.py` | Agenda as execuções automáticas |
| `logger_config.py` | Configura os registros de execução |

## 3. Tecnologias e APIs Utilizadas

### Linguagem

- **Python:** linguagem utilizada para desenvolver a lógica de automação, integração entre serviços e processamento dos dados.

### Bibliotecas

- **Requests:** realiza requisições HTTP para comunicação com serviços externos.
- **Python-dotenv:** permite carregar variáveis de ambiente armazenadas no arquivo `.env`.
- **APScheduler:** responsável pelo agendamento automático das execuções.
- **XML ElementTree:** biblioteca utilizada para interpretar e processar os feeds RSS em XML.
- **Logging:** recurso nativo do Python utilizado para registrar eventos e erros.

### Serviços e APIs

| Serviço | Utilização |
|---|---|
| Open-Meteo API | Consulta da previsão meteorológica |
| MIT News RSS | Notícias sobre Inteligência Artificial |
| Game Developer RSS | Notícias sobre desenvolvimento de jogos |
| Telegram Bot API | Envio das mensagens ao Telegram |

### Protocolos e formatos

- **HTTP/HTTPS:** comunicação com os serviços externos.
- **JSON:** formato utilizado na resposta da API meteorológica e na comunicação com o Telegram.
- **XML/RSS:** formato utilizado na distribuição e leitura das notícias.
- **Cron:** configuração de agendamento das execuções.

## 4. Pré-requisitos e Como Executar

### Pré-requisitos

Antes de executar o projeto, é necessário possuir:

- Python instalado.
- Git instalado.
- Conta no Telegram.
- Bot criado por meio do BotFather.
- Token de acesso do bot.
- Chat ID da conversa com o bot.

### 4.1. Clonar o repositório

```bash
git clone URL_DO_SEU_REPOSITORIO
```

Acesse a pasta:

```bash
cd dailyes
```

### 4.2. Criar o ambiente virtual

```bash
python -m venv .venv
```

Ative o ambiente virtual no Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 4.3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4.4. Configurar as variáveis de ambiente

Crie uma cópia do arquivo `.env.example` com o nome `.env`.

Configure as seguintes variáveis:

```env
TOKEN=SEU_TOKEN_DO_TELEGRAM
CHAT_ID=SEU_CHAT_ID
```

**Importante:** o arquivo `.env` contém informações privadas e não deve ser enviado ao GitHub.

O projeto utiliza o `.gitignore` para impedir o versionamento desse arquivo.

### 4.5. Executar manualmente

Para executar a coleta de informações e enviar o resumo imediatamente:

```bash
python src/main.py
```

### 4.6. Executar com agendamento automático

Para iniciar o agendador:

```bash
python src/scheduler.py
```

O sistema ficará aguardando o horário programado para executar a automação diariamente às 08:00.

O fuso horário configurado é:

```text
America/Sao_Paulo
```

Para encerrar a execução, utilize `CTRL + C`.

**Observação:** o processo do agendador precisa permanecer em execução e o computador precisa estar ligado para que os disparos aconteçam. No Windows, também é possível utilizar o Agendador de Tarefas para iniciar o programa automaticamente.


## 5. Demonstração e Resultados

### Resultado do envio pelo Telegram

O Daily Tech Briefing envia uma mensagem contendo
a previsão do tempo e notícias de IA e desenvolvimento de jogos.

![Primeira parte do resumo no Telegram](docs/images/telegram-demo-1.png)

![Continuação do resumo no Telegram](docs/images/telegram-demo-2.png)

### Registro de execução

O sistema registra as etapas da automação,
permitindo acompanhar consultas e resultados.

![Logs de execução](docs/images/logs-demo.png)


### Registro de execução

O sistema também possui um mecanismo de logging, que permite acompanhar as execuções e identificar possíveis falhas.

Arquivo de registro:

```text
logs/daily_briefing.log
```

Exemplo de eventos registrados:

```text
INFO | Iniciando Daily Tech Briefing.
INFO | Consultando previsão do tempo.
INFO | Previsão do tempo obtida com sucesso.
INFO | Consultando notícias de inteligência artificial.
INFO | Consultando notícias de desenvolvimento de jogos.
INFO | Enviando resumo para o Telegram.
INFO | Resumo enviado com sucesso.
INFO | Execução do Daily Tech Briefing encerrada.
```

### Tratamento de erros

Foram implementadas verificações para lidar com situações como:

- Falhas de conexão com serviços externos.
- Tempo limite de requisições.
- Respostas HTTP com erros.
- Falhas na interpretação de dados XML e JSON.
- Ausência de informações retornadas pelas fontes.
- Falhas no envio de mensagens ao Telegram.

## 6. Melhorias Futuras — Roadmap

O projeto possui possibilidades de evolução para ampliar sua utilidade e oferecer uma experiência ainda mais completa.

- [ ] **Personalização de conteúdo:** permitir configurar cidades, categorias de notícias e quantidade de informações recebidas.
- [ ] **Interface de gerenciamento:** desenvolver uma interface web para visualizar os dados coletados, configurar horários e acompanhar o histórico das execuções.
- [ ] **Inteligência artificial para resumir notícias:** integrar um modelo de IA para gerar resumos automáticos e destacar os assuntos mais relevantes do dia.

---

## Autor
Renan Pacheco
Projeto desenvolvido como trabalho prático da disciplina **Automação e Programabilidade em Redes**.

**Daily Tech Briefing — Informação organizada e automatizada para o seu dia.**
