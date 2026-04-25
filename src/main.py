from fastapi import FastAPI , HTTPException 
from src.utils import get_XAI_Response
from src.schemas import chatRequest, chatResponse

app=FastAPI(title="AI BACKEND")

@app.post("/chat", response_model=chatResponse)
async def chat_endpoint(request: chatRequest):
    try:
        answer=get_XAI_Response(request.history)
    except Exception as e:
        # If xAI is down or the key is wrong, send a professional error
        raise HTTPException(status_code=500, detail=f"AI Bridge Failed: {str(e)}")
    return chatResponse(response=answer)


if __name__ == "__main__":
    main()
