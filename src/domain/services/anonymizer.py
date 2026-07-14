import re

class PIIAnonymizerService:
    @staticmethod
    def anonymize(text: str) -> str:

        text = re.sub(r'[\w\.-]+@[\w\.-]+\.\w+', '[EMAIL_REDACTED]', text)

        text = re.sub(r'\d{3}\.\d{3}\.\d{3}-\d{2}|\d{11}', '[CPF_REDACTED]', text)

        text = re.sub(r'\(?\d{2}\)?\s?\d{4,5}-?\d{4}', '[PHONE_REDACTED]', text)
        return text

