import os
from pathlib import Path
from dotenv import load_dotenv
import google.generativeai as genai

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

ARQUIVO_BASE = Path(__file__).parent / "secret.txt"
MODELO_PADRAO = "gemini-3.1-flash-lite"
PERGUNTA_PADRAO = "Qual é o nome da capivara do rei de Atlântida e o que ela come?"


def configurar_modelo(nome_modelo: str = MODELO_PADRAO) -> genai.GenerativeModel:
    """Configura a API do Gemini usando a chave armazenada no .env."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "Variável GEMINI_API_KEY não encontrada. "
            "Crie um arquivo .env baseado no .env.example e adicione sua chave."
        )
    genai.configure(api_key=api_key, transport="rest")
    return genai.GenerativeModel(nome_modelo)


def carregar_documento(caminho: Path) -> str:
    """Etapa de Retrieval (Recuperação): lê o documento local."""
    if not caminho.exists():
        raise FileNotFoundError(
            f"Documento de contexto não encontrado em: {caminho}"
        )
    return caminho.read_text(encoding="utf-8").strip()


def montar_prompt(contexto: str, pergunta: str) -> str:
    """Etapa de Augmentation (Aumento): combina o contexto local com a pergunta."""
    return (
        "Você é um assistente que responde perguntas com base estritamente no documento fornecido.\n"
        "Se a resposta não estiver no documento, diga claramente que não há informação suficiente.\n\n"
        f"--- DOCUMENTO ---\n{contexto}\n--- FIM DO DOCUMENTO ---\n\n"
        f"Pergunta: {pergunta}"
    )


def consultar_rag(pergunta: str, caminho_documento: Path = ARQUIVO_BASE) -> str:
    """Executa o fluxo completo: Retrieval -> Augmentation -> Generation."""
    contexto = carregar_documento(caminho_documento)
    prompt = montar_prompt(contexto, pergunta)
    modelo = configurar_modelo()

    resposta = modelo.generate_content(prompt)
    return resposta.text


def consultar_sem_contexto(pergunta: str) -> str:
    """Consulta o LLM diretamente, sem injetar o documento local (para comparação)."""
    modelo = configurar_modelo()
    resposta = modelo.generate_content(pergunta)
    return resposta.text


def main() -> None:
    print("=== Assistente RAG com Documento Local ===\n")
    pergunta_usuario = input(
        f"Digite sua pergunta (ou pressione Enter para usar a padrão):\n> "
    ).strip()
    pergunta = pergunta_usuario or PERGUNTA_PADRAO

    print("\nConsultando base local e gerando resposta...")
    try:
        resposta = consultar_rag(pergunta)
        print("\n--- RESPOSTA DA IA ---")
        print(resposta)
    except Exception as erro:
        print(f"\n[Erro] {erro}")


if __name__ == "__main__":
    main()