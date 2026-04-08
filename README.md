# 🤖 Projeto: Agent01 - Agente de Inteligência Artificial

## 👩‍💻 Sobre o Projeto

O **Agent01** é um projeto de Inteligência Artificial desenvolvido com foco em aprendizado prático e aplicação real de agentes conversacionais.

A proposta foi construir um agente capaz de **interpretar perguntas, buscar informações e gerar respostas inteligentes**, utilizando o **Google ADK** e modelos modernos como o Gemini.

Este projeto faz parte da minha evolução na área de tecnologia, com foco em **IA, automação e desenvolvimento backend**.

---

## 🎯 Objetivos do Projeto.

* Desenvolver um agente de IA funcional
* Integrar ferramentas externas (ex: busca na web)
* Trabalhar com variáveis seguras utilizando `.env`
* Aplicar boas práticas de arquitetura
* Explorar o ecossistema de agentes inteligentes

---

## 🧠 Tecnologias Utilizadas

* **Python 3.11+**
* **Google ADK**
* **FastAPI**
* **Uvicorn**
* **Pydantic**
* **dotenv**

---

## ⚙️ Arquitetura do Projeto

O projeto segue uma estrutura simples e organizada:

```
agent01/
│── agent.py        # Definição do agente
│── __init__.py     # Inicialização do módulo
│── .env            # Variáveis de ambiente (segurança)
│── requirements.txt
│──index.html

```

---

## 🔐 Segurança com `.env`

Para proteger dados sensíveis como chaves de API, foi utilizado o arquivo `.env`.

### Exemplo:

```
GOOGLE_API_KEY=your_api_key_here
```

✔ Evita exposição de dados no código
✔ Segue boas práticas de segurança

---

## 🚀 Como Executar

### 1. Clonar o projeto

```
git clone https://github.com/MariaaPcsa/agente-de-ia.git
cd agente-de-ia/agent01
```

### 2. Criar ambiente virtual

```
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar dependências

```
pip install -r requirements.txt
```

### 4. Rodar o agente

```
adk web
```

A aplicação estará disponível em:

```
http://localhost:8000
```

---

## 🧩 Implementação do Agente

O agente foi criado utilizando o modelo **Gemini** e integrado com uma ferramenta de busca:

```python
from google.adk.agents.llm_agent import Agent
from google.adk.tools.google_search_tool import google_search

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='Assistente inteligente para responder perguntas',
    instruction='Responda perguntas do usuário da melhor forma possível',
    tools=[google_search]
)
```

---

## ⚠️ Desafios Enfrentados

Durante o desenvolvimento, alguns problemas foram identificados:

### 🔸 Erro de validação de tools

* Causa: importação incorreta da ferramenta
* Solução: importar a função correta ao invés do módulo

### 🔸 Configuração de ambiente

* Ajustes necessários no `.env`
* Garantir leitura correta das variáveis

---

## 📈 Evolução do Projeto

Este projeto pode evoluir para:

* 🔹 Sistema multi-agentes
* 🔹 Memória de conversação
* 🔹 Integração com banco de dados
* 🔹 Interface web personalizada (React)
* 🔹 API própria para consumo externo

---

## 💡 Aprendizados

Com este projeto, desenvolvi conhecimentos em:

* Criação de agentes de IA
* Integração com APIs e ferramentas
* Estruturação de projetos Python
* Segurança com variáveis de ambiente
* Debug de erros com Pydantic e FastAPI

---

## 🌐 Sobre Mim

Sou estudante de tecnologia com foco em transição de carreira para a área de desenvolvimento, com interesse em:

* Backend (Java / APIs)
* Inteligência Artificial
* Automação
* Desenvolvimento Web

Este projeto representa minha evolução prática na área de IA aplicada.

---

## 📌 Próximos Passos

* Criar novos agentes especializados
* Integrar com projetos maiores
* Publicar versão com interface gráfica
* Adicionar autenticação de usuários

---

## 🤝 Contato

* GitHub: https://github.com/MariaaPcsa

---

## ⭐ Destaque

Este projeto demonstra minha capacidade de:

✔ Aprender novas tecnologias
✔ Resolver problemas reais
✔ Aplicar boas práticas de desenvolvimento
✔ Evoluir continuamente como desenvolvedora

---


# 🤖 Como Criar um Novo Agente com Google ADK

Guia passo a passo para configurar e executar um agente de IA utilizando o **Google ADK (Agent Development Kit)** com o modelo **Gemini**.

---

## 📌 Visão Geral

O Google ADK permite criar agentes inteligentes que:

* Interpretam perguntas
* Utilizam ferramentas externas (ex: busca)
* Geram respostas com IA (Gemini)

---

## ✅ 1. Pré-requisitos

Antes de começar, você precisa ter instalado:

* Python 3.10 ou superior
* pip (gerenciador de pacotes do Python)

### 🔍 Verificar instalação

```bash
python --version
pip --version
```

---

## 📦 2. Instalar Dependências

Instale os pacotes necessários:

```bash
pip install google-generativeai
pip install google-adk
```

📌 Esses pacotes permitem:

* Uso do modelo Gemini
* Criação e execução de agentes

---

## 🔐 3. Criar API Key (Gemini)

1. Acesse:
   https://aistudio.google.com/

2. Gere sua chave de API

3. Guarde com segurança (você usará no `.env`)

---

## ⚙️ 4. Criar um Novo Agente

Execute no terminal:

```bash
adk create agent01
```

### Durante a criação:

```text
Choose a model for the root agent:
1. gemini-2.5-flash
2. Other models (fill later)
Choose model (1, 2): 1

1. Google AI
2. Vertex AI
Choose a backend (1, 2): 1
```

✔ Escolha recomendada:

* Modelo: **gemini-2.5-flash**
* Backend: **Google AI**


## 📂 Estrutura Gerada

Após o comando, será criada a pasta:

```
agent01/
│── agent.py
│── __init__.py
│── .env
```

---

## 🔐 5. Configurar o `.env`

Abra o arquivo `.env` e adicione sua API Key:

```env
GOOGLE_API_KEY=cole_sua_chave_aqui
```

📌 Importante:

* Nunca compartilhe esse arquivo
* Adicione ao `.gitignore`

---

## ▶️ 6. Executar o Agente

No terminal:

```bash
adk web
```

---

## 🌐 7. Acessar no Navegador

Abra:

```
http://localhost:8000
```

---

## 🧠 Exemplo de Agente

```python
from google.adk.agents.llm_agent import Agent
from google.adk.tools.google_search_tool import google_search

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='Assistente inteligente',
    instruction='Responda perguntas do usuário',
    tools=[google_search]
)
```

---

## ⚠️ Problemas Comuns

### ❌ Erro: tool não é callable

```text
ValidationError: tools.0.callable
```

### ✔ Solução:

Importar corretamente:

```python
from google.adk.tools.google_search_tool import google_search
```

---

## 🚀 Próximos Passos

* Criar múltiplos agentes
* Adicionar memória de conversa
* Integrar com banco de dados
* Criar interface web (React)

---

## 🎯 Conclusão

Com esse setup você já consegue:

✔ Criar agentes de IA
✔ Usar o modelo Gemini
✔ Integrar ferramentas externas
✔ Rodar localmente com interface web

---

🧪 TESTES
✅ Teste básico

Abra no navegador:

http://localhost:10000
✅ Teste da rota do agente

Se você criou /ask:

http://localhost:10000/ask?q=O que é IA?
✅ Testar no Swagger (muito útil)

FastAPI já gera interface automática:

http://localhost:10000/docs

PASSO 5 — Deploy no Render
Acesse: https://render.com
Clique em New → Web Service
Conecte seu GitHub
Selecione seu repositório

💡 Dica: Esse é o primeiro passo para construir sistemas mais avançados com IA e automação.
