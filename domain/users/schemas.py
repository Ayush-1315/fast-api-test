from pydantic import BaseModel
class User(BaseModel):
    id: int
    username: str
    fullname: str
    age: int
    description: str
    sex: str

class UpdateUser(BaseModel):
    username: str
    fullname: str
    age: int
    description: str
    