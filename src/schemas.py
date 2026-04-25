from pydantic import BaseModel

class chatRequest(BaseModel):
    history : list

class chatResponse(BaseModel):
    response : str

if __name__ == "__main__":
    main()