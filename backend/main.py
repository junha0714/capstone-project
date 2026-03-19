import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("OPENAI_API_KEY가 없습니다. .env 파일을 확인하세요.")

client = OpenAI(api_key=api_key)

class TextRequest(BaseModel):
    text: str

@app.get("/")
def root():
    return {"message": "hello fastapi"}

@app.post("/summarize")
def summarize(req: TextRequest):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "너는 내용을 간단하게 2문장으로 요약하는 도우미야."},
                {"role": "user", "content": req.text}
            ]
        )

        summary = response.choices[0].message.content
        return {"summary": summary}

    except Exception as e:
        print("=== summarize error ===")
        print(repr(e))
        raise HTTPException(status_code=500, detail=str(e))