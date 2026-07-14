import streamlit as st
import os
import sys
from dotenv import load_dotenv

# Adds the project root to sys.path to allow absolute imports from 'src'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from src.infrastructure.ml.sklearn_sentiment import SklearnSentimentClassifier
from src.infrastructure.llm.gemini_provider import GeminiLLMProvider
from src.application.process_feedback import ProcessFeedbackUseCase

load_dotenv()

st.set_page_config(page_title="Smart Feedback Hub", layout="wide")
st.title("🛡️ Smart Feedback & Insights Hub (LGPD Compliant)")

# Injeção de Dependências
@st.cache_resource
def get_use_case():
    sentiment_model = SklearnSentimentClassifier()
    llm_provider = GeminiLLMProvider(api_key=os.getenv("GEMINI_API_KEY"))
    return ProcessFeedbackUseCase(sentiment_model, llm_provider)

use_case = get_use_case()

user_input = st.text_area(
    "Cole aqui as avaliações",
    height=150,
    value="O produto atrasou muito! Meu email e joao@email.com\nPessimo serviço e atendimento horrível cpf 123.456.789-00\nExcelente atendimento, adorei tudo!\n3 de 5 estrelas"
)

if st.button("Processar Feedbacks"):
    if user_input.strip():
        feedbacks = [line.strip() for line in user_input.split("\n") if line.strip()]
        
        with st.spinner("Anonimizando dados e processando IA..."):
            result = use_case.execute(feedbacks)

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("📊 Análise de Sentimento & Anonimização")
            for item in result["items"]:
                st.write(f"**Original:** {item.raw_content}")
                st.write(f"🔒 **Anonimizado:** `{item.anonymized_content}`")
                st.write(f"🏷️ **Sentimento (ML):** `{item.sentiment}`")
                st.divider()

        with col2:
            st.subheader("🤖 Plano de Ação Executivo (LLM)")
            st.markdown(result["action_plan"])
    else:
        st.warning("Por favor, insira ao menos um feedback.")