import os
from dotenv import load_dotenv
load_dotenv()
import google.generativeai as genai
genai.configure(api_key=os.environ['GEMINI_API_KEY'])
models = ['gemini-3.5-flash', 'gemini-flash-latest', 'gemini-2.5-flash-lite', 'gemini-2.0-flash-lite']
import sys
for m in models:
    try:
        model = genai.GenerativeModel(m)
        res = model.generate_content('test')
        print(f'SUCCESS: {m}')
        sys.exit(0)
    except Exception as e:
        print(f'FAILED {m}: {e}')
