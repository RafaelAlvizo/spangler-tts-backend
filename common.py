import os

BASE_TMP = os.path.join(os.path.dirname(__file__), "tmp")
OPENAI_TMP = os.path.join(BASE_TMP, "openai")

os.makedirs(BASE_TMP, exist_ok=True)
os.makedirs(OPENAI_TMP, exist_ok=True)

TEMP_PATH = OPENAI_TMP
