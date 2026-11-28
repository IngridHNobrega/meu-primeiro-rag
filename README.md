# Assistente de Q&A sobre Documentos Locais (RAG com Gemini)

Projeto prático de **In-Context RAG (Retrieval-Augmented Generation)** em Python utilizando a API do Google Gemini.  
O objetivo é demonstrar como fundamentar (*grounding*) respostas de um LLM usando uma base de conhecimento local inédita, evitando alucinações.

## Problema e Solução

Modelos de linguagem (LLMs) não conhecem documentos privados ou informações criadas após o treinamento — e, quando questionados sobre eles, podem inventar respostas (alucinar).

Este projeto resolve esse cenário aplicando as três etapas do RAG:
1. **Retrieval (Recuperação):** lê um documento `.txt` armazenado localmente com informações inéditas/privadas.
2. **Augmentation (Aumento):** injeta o conteúdo recuperado no prompt junto com a pergunta do usuário e uma instrução restritiva (*grounding*).
3. **Generation (Geração):** envia o prompt combinado para a API do Gemini, que responde exclusivamente com base no documento fornecido.

## Arquitetura

```mermaid
flowchart LR
    A["Documento Local (.txt)"] --> B["Leitura em Python (Retrieval)"]
    U["Pergunta do Usuário"] --> C["Prompt Aumentado (Augmentation)"]
    B --> C
    C --> D["Google Gemini API (Generation)"]
    D --> E["Resposta Fundamentada"]
```

## Demonstração: Com Contexto vs. Sem Contexto

Para ver a lógica do RAG em ação passo a passo (primeiro **com** o documento local e depois **sem** contexto, comparando as respostas), abra o notebook:

- **[demonstracao_rag.ipynb](./demonstracao_rag.ipynb)**

## Tecnologias Utilizadas

- **Python 3**
- **Google Gemini API** (`google-generativeai`)
- **python-dotenv** (gerenciamento seguro de credenciais)

## Como Executar Localmente

1. **Clone o repositório** e entre na pasta do projeto.
2. **Crie e ative um ambiente virtual** (opcional, recomendado):
   ```bash
   python -m venv .venv
   # Windows (PowerShell):
   .venv\Scripts\Activate.ps1
   # Linux/macOS:
   source .venv/bin/activate
   ```
3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure sua chave de API:**
   - Copie `.env.example` para `.env`.
   - Substitua `sua_chave_api_aqui` pela sua chave da API do Gemini.
5. **Execute o script:**
   ```bash
   python meu_rag.py
   ```

## Próximos Passos (Roadmap)

- [ ] Suporte a múltiplos arquivos (`.pdf`, `.md`, `.docx`)
- [ ] Divisão de textos grandes (*chunking*) e busca semântica com *embeddings* + banco vetorial (ChromaDB / FAISS)
- [ ] Interface web interativa com Streamlit
