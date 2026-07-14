<div align="center">
  <h1>🛡️ Smart Feedback & Insights Hub</h1>
  <p><strong>Análise de feedback de clientes com IA e conformidade nativa com a LGPD.</strong></p>

  <p>
    <img src="https://img.shields.io/badge/Python-3.12+-blue.svg" alt="Python Version" />
    <img src="https://img.shields.io/badge/Streamlit-App-FF4B4B.svg" alt="Streamlit" />
    <img src="https://img.shields.io/badge/Gemini-AI-8A2BE2.svg" alt="Gemini AI" />
    <img src="https://img.shields.io/badge/scikit--learn-ML-F7931E.svg" alt="Scikit-Learn" />
    <img src="https://img.shields.io/badge/LGPD-Compliant-success.svg" alt="LGPD" />
  </p>
</div>

## 📖 Visão Geral

O **Smart Feedback Hub** é uma aplicação web moderna e responsiva projetada para ajudar empresas a processar avaliações de clientes de forma segura e inteligente. Ele combina Machine Learning tradicional com avançados Modelos de Linguagem Grande (LLMs) para extrair insights valiosos de feedbacks brutos, tudo isso mantendo estrita conformidade com regulamentações de privacidade de dados como a LGPD (Lei Geral de Proteção de Dados).

## ✨ Principais Funcionalidades

- **🔒 Anonimização de PII (LGPD):** Identifica e mascara automaticamente Informações Pessoais Identificáveis (como e-mails, CPFs, etc.) antes de qualquer dado ser processado ou analisado.
- **🏷️ Análise de Sentimento:** Utiliza um classificador customizado construído com `scikit-learn` para categorizar instantaneamente o feedback em sentimentos (Positivo, Neutro, Negativo).
- **🤖 Plano de Ação com IA:** Integra-se ao **Google Gemini 3.5 Flash** para analisar avaliações negativas em massa e gerar um plano de ação executivo estratégico de 3 pontos para melhorar a Experiência do Cliente (CX).
- **📊 Dashboard Interativo:** Uma interface limpa e fácil de usar construída com **Streamlit** para visualizar o texto original, o texto anonimizado, as tags de sentimento e o relatório gerado pela IA, lado a lado.

## 🏗️ Arquitetura

Este projeto segue os princípios de **Clean Architecture** (Arquitetura Limpa) para garantir modularidade, escalabilidade e manutenibilidade:

```text
src/
├── domain/             # Regras de negócio centrais, entidades (FeedbackItem) e interfaces
├── application/        # Casos de uso (ProcessFeedbackUseCase) que orquestram o fluxo
├── infrastructure/     # Integrações externas (Gemini LLM, modelos ML Sklearn)
└── presentation/       # Camada de UI (Streamlit App)
```

## 🚀 Como Começar

### Pré-requisitos

- Python 3.12+
- Uma Chave de API do Google Gemini

### Instalação

1. **Clone o repositório**

   ```bash
   git clone https://github.com/seuusuario/smart-feedback-hub.git
   cd smart-feedback-hub
   ```

2. **Crie um ambiente virtual (Opcional, mas recomendado)**

   ```bash
   python -m venv venv
   source venv/bin/activate  # No Windows: venv\Scripts\activate
   ```

3. **Instale as dependências**

   ```bash
   pip install -r requirements.txt
   ```

4. **Variáveis de Ambiente**

   Crie um arquivo `.env` na raiz do seu projeto e adicione sua Chave de API do Gemini:
   ```env
   GEMINI_API_KEY=sua_chave_api_gemini_aqui
   ```

### Executando a Aplicação

Inicie o servidor de desenvolvimento do Streamlit:

```bash
streamlit run src/presentation/app.py
```

A aplicação será aberta automaticamente no seu navegador em `http://localhost:8501`.

## 💡 Como Usar

1. Abra a aplicação.
2. Cole os feedbacks dos clientes na área de texto (um por linha). Inclua dados fictícios (PII) como e-mails ou CPFs para testar a anonimização!
3. Clique em **"Processar Feedbacks"**.
4. Visualize os dados anonimizados e a análise de sentimento no lado esquerdo, e o plano de ação executivo gerado pela IA no lado direito.

---
*Feito com ❤️ para criar Experiências de Cliente melhores e mais seguras.*
