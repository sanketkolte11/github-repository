from pydantic import BaseModel,Field
from datetime import datetime,UTC
from uuid import UUID,uuid4

class baserecord(BaseModel):
    id : UUID = Field(default_factory=uuid4)
    created_at : datetime = Field(default_factory=lambda : datetime.now(UTC))
    status : str = "active"

class dataset(baserecord):
    name : str
    row : str
    status : str = "ready"

class traningmodel(baserecord):
    model_name : str
    accuracy : float

data1 = dataset(name="pydantic",row="99")
train1 = traningmodel(model_name="astra",accuracy=190.0)

print(data1)
print("--"*10)
print(train1)

print(" | |"*10)
from typing import TypeVar, Generic
'''Definition: TypeVar is used to create a variable that represents a data type.

In simple English: Instead of fixing a data type, we create a variable that can represent different data types.

Marathi: समजा आपल्याला असा function बनवायचा आहे जो कधी int, कधी str, तर कधी float value accept करेल. त्यासाठी आपण TypeVar वापरू शकतो.'''

#genreic
'''Definition: Generic allows us to create a class that can work with different data types using TypeVar.

In simple English: TypeVar creates a type variable, and Generic uses that variable inside a reusable class.

Marathi: TypeVar ने आपण type variable तयार केला. आता त्या variable चा वापर करून एकच class वेगवेगळ्या data types साठी वापरू शकतो. यालाच Generic म्हणतात.'''

from pydantic import BaseModel,Field,ValidationError

T = TypeVar("T")

class simplestud(BaseModel):
    name : str
    gpa : float

class responsee(BaseModel, Generic[T]):
    sucess : bool
    massage : str
    data : T

che = responsee[simplestud](
    sucess=True,
    massage="test masssgae",
    data={
    "name":"ram",
    "gpa":19.0
    })
 
print(che)

# print()
# print(che.data.name)
# print(type(che.data)) 

#invalid seanrio

try:
    responsee[simplestud](sucess=True,massage="new check",data={"name":323,"gpa":"19"})
except ValidationError as e:
    print(f"number of error : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']},masg:{i['msg']}")

print("| - |"*10)

#how to reuse of the genric class

class product(BaseModel):
    p_name : str
    price : int

r_responce = responsee[product](sucess=True,massage="how to reuse",data={"p_name":"kinderjoy","price":50})

print(r_responce)

class bachresult(BaseModel, Generic[T]):
    total : int
    item : list[T]


print("~"*20)
#what if the output in list 

class batchresult(BaseModel,Generic[T]):#GEnric class
    total : int
    items : list[T]

class predict(BaseModel):
     label : str
     score : float

b = batchresult[predict](total=50,items=[
    {"label":"file_junk","score":0.92},
    {"label":"spam","score":0.95}
])

print(b)
print(b.items[1].score)


print(">-< "*10)



InputT = TypeVar("InputT")
OutputT = TypeVar("OutputT")


class evalrecoerd(BaseModel,Generic[InputT , OutputT]):
    inputT : InputT
    outputT : OutputT

class prompt(BaseModel):
    text : str

class answer(BaseModel):
    responce : str
    confindance : float


checkk  = evalrecoerd[prompt , answer](inputT={"text":"hii.."},outputT={"responce":"hello....","confindance":0.99})

print(checkk)

print("--"*20)
try:
  class testdemo(BaseModel):
      title : str
      subtask : list[testdemo] = Field(default_factory=list)
except NameError as e:
    print(e)

print("-|-"*10)

class agenttask(BaseModel):
    title : str
    complete : bool = False
    subtask : list[agenttask] = Field(default_factory=list)


agenttask.model_rebuild()

p1 = agenttask(title="check_model",subtask=[
    {"title":"recheck","complete":True},
    {"title":"extra_check","subtask":[
        {"title":"bio"},
        {"title":"new_data"}
    ]}
])

print(p1)


print(p1.title)
print(p1.subtask[0].title)
print(p1.subtask[1].subtask[0].title)


#mutul recurssion

class author(BaseModel):
    name :str
    book :list["Book"] = Field(default_factory=list)

class Book(BaseModel):
    title : str
    co_author : list["author"] = Field(default_factory=list)

author.model_rebuild()
Book.model_rebuild()


k1 = author(name='ram',book=[{"title":"ML","co_author":[{"name":"raju"}]}])

print(k1)
