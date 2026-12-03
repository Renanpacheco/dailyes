
import requests
import xml.etree.ElementTree as ET


def buscar_noticias_ia():
    """
    Busca notícias sobre inteligência artificial
    utilizando o feed RSS do MIT News.
    """

    url = "https://news.mit.edu/rss/topic/artificial-intelligence2"

    try:
        resposta = requests.get(
            url,
            timeout=15,
            headers={"User-Agent": "DailyTechBriefing/1.0"}
        )

        resposta.raise_for_status()

        # Converte o conteúdo XML recebido
        raiz = ET.fromstring(resposta.content)

        noticias = []

        # Percorre as notícias do feed RSS
        for item in raiz.findall(".//item"):

            titulo = item.findtext("title")
            link = item.findtext("link")
            data = item.findtext("pubDate")

            # Valida os campos essenciais
            if not titulo or not link:
                continue

            noticias.append({
                "titulo": titulo.strip(),
                "link": link.strip(),
                "data": data.strip() if data else "Data não informada"
            })

            # Limita a quantidade de notícias
            if len(noticias) == 5:
                break

        return noticias

    except requests.exceptions.Timeout:
        print("Erro: o feed de notícias demorou muito para responder.")

    except requests.exceptions.HTTPError as erro:
        print(f"Erro HTTP ao buscar notícias: {erro}")

    except requests.exceptions.RequestException as erro:
        print(f"Erro de conexão ao buscar notícias: {erro}")

    except ET.ParseError as erro:
        print(f"Erro ao interpretar o XML: {erro}")

    return []


def exibir_noticias_ia(noticias):
    """Exibe as notícias encontradas."""

    print("\n===== NOTÍCIAS DE INTELIGÊNCIA ARTIFICIAL =====")

    if not noticias:
        print("Nenhuma notícia encontrada.")
        return

    for indice, noticia in enumerate(noticias, start=1):
        print(f"\n{indice}. {noticia['titulo']}")
        print(f"Data: {noticia['data']}")
        print(f"Link: {noticia['link']}")

    print("\n===============================================")


if __name__ == "__main__":
    noticias = buscar_noticias_ia()
    exibir_noticias_ia(noticias)
