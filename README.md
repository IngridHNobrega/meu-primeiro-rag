# Meu Primeiro RAG com Gemini

Olá! Este é o meu primeiro projetinho prático de **In-Context RAG (Retrieval-Augmented Generation)** em Python, usando a API do Google Gemini.

A ideia aqui é simples e direta: mostrar na prática como uma IA responde quando recebe um documento local como apoio e o que acontece quando ela tenta responder à mesma pergunta sem esse contexto.

## Como funciona na prática

Modelos de linguagem não têm acesso a arquivos locais ou informações inéditas. Para resolver isso, o projeto segue três passos bem claros:

1. **Recuperação (Retrieval):** o código lê um arquivo `.txt` local (`secret.txt`) com uma informação inventada que o modelo nunca viu antes.
2. **Aumento (Augmentation):** esse texto é combinado com a pergunta no prompt, junto com a orientação de responder apenas com base no documento.
3. **Geração (Generation):** o Gemini recebe tudo isso e gera uma resposta certinha, sem inventar dados.

```mermaid
flowchart LR
    A["Documento Local (.txt)"] --> B["Leitura em Python"]
    U["Pergunta"] --> C["Prompt com Contexto"]
    B --> C
    C --> D["Google Gemini API"]
    D --> E["Resposta Fundamentada"]
```

## Demonstração: com contexto vs. sem contexto

Para ver a lógica funcionando passo a passo, é só você dar uma olhadinha no notebook comparativo já executado:

- **[demonstracao_rag.ipynb](./demonstracao_rag.ipynb)**

Nele eu faço a mesma pergunta duas vezes: primeiro enviando o conteúdo de `secret.txt` e depois sem contexto nenhum, para ficar bem visível a diferença nas respostas.

## Tecnologias usadas

- **Python 3**
- **Google Gemini API** (`google-generativeai`)
- **python-dotenv** para cuidar da chave de API de forma segura
- **Jupyter Notebook** para a demonstração comparativa

## Como testar na sua máquina

1. Clone o repositório e entre na pasta do projeto.
2. Crie e ative um ambiente virtual:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
3. Instale as dependências:
   ```powershell
   pip install -r requirements.txt
   ```
4. Crie um arquivo `.env` usando o `.env.example` como base e coloque a sua `GEMINI_API_KEY`.
5. Execute o script no terminal ou abra o notebook `demonstracao_rag.ipynb`:
   ```powershell
   python meu_rag.py
   ```

## Próximos passos

- [ ] Ler outros formatos de arquivo (`.pdf`, `.md`, `.docx`)
- [ ] Dividir textos maiores em partes (*chunking*) com busca semântica e banco vetorial (ChromaDB ou FAISS)
- [ ] Criar uma interface web simples com Streamlit

## Feito com <3 por Ingrid Hanna 
