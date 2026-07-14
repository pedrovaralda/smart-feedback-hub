import os
import google.generativeai as genai
from src.domain.interfaces.llm_service import ILLMProvider

class GeminiLLMProvider(ILLMProvider):
    def __init__(self, api_key: str = None):
        key = api_key or os.getenv("GEMINI_API_KEY")
        if not key:
            raise ValueError("GEMINI_API_KEY não configurada em ambiente seguro.")
        genai.configure(api_key=key)
        self.model = genai.GenerativeModel('gemini-3.5-flash')

    def generate_action_plan(self, negative_feedbacks: list[str]) -> str:
        if not negative_feedbacks:
            return "Nenhum feedback negativo identificado para análise."

        prompt = f"""
        Você é um consultor especialista em CX. Analise os seguintes feedbacks NEGATIVOS (anonimizados):
        
        {'\n'.join(f'- {fb}' for fb in negative_feedbacks)}
        
        Gere um relatório executivo curto e um plano de ação em 3 tópicos prioritários para resolver estes problemas.
        """
        response = self.model.generate_content(prompt)
        return response.text