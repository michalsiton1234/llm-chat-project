# LLM Chat

צ'אט עם OpenAI Responses API.

## התקנה

```
pip install -r requirements.txt
```

צרי קובץ `.env` עם השורה:

```
OPENAI_API_KEY=המפתח-שלך
```

## הרצה

שלב א (שורת פקודה):

```
python chat.py
```

שלב ב (אתר):

```
uvicorn main:app --reload
```

ואז לפתוח `http://127.0.0.1:8000`
