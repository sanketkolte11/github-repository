

from pydantic import BaseModel,Field,ValidationError
from decimal import Decimal

 
 
class tranningmodel(BaseModel):
    id : int = Field(gt=0 , le = 1000)
    batch_size : int = Field(gt=0 ,multiple_of=8)
    lerning_rate : float = Field(gt=0.0 , le=1.0 ,allow_inf_nan=False)
    budget : Decimal = Field(gt= 0,max_digits=8,decimal_places=2)

#valid senario
a=tranningmodel(id=12,batch_size=32,lerning_rate=0.8,budget=12.20)
print(a)

print("^"*20)
#invalid senario
try:
    tranningmodel(id=1200,batch_size=15,lerning_rate=9.2,budget=12.20)
except ValidationError as e:
    print(f"number or errror found in case : {e.error_count()}")
    for i in e.errors():
        print(f" field :{i['loc']} , masg : {i['msg']}")


'''it will give an errror beacause the value fail while validating'''
print("-"*20)

#String constrain 

from typing import Annotated
from pydantic import BaseModel,ValidationError,Field,StringConstraints

cleanstring = Annotated[str , StringConstraints(strip_whitespace=True, min_length=2, to_upper=True)]
checkrollno = Annotated[str , StringConstraints(strip_whitespace=True , to_upper=True , pattern="^[A-Za-z]{2,5}-\d{3}$")]
'''^ symbol start ,[A-za-z] capital and small abcd,{2,5}length of abcd ,-\d mean digit ,{3} for 3 digit length , $ for end the expression'''

class prac(BaseModel):
    name : cleanstring
    roll_no : checkrollno

#valid senario

b = prac(name=" ram ",roll_no="asdb-234")
print(b)
print(">"*20)
#valid using regex(regular experssion)
b1 = prac(name=" Shamm   ",roll_no="abc-123")
print(b1)
print("<"*20)
#inavalid senario 
try:
    prac(name=" K",roll_no="abcds-21312")
except ValidationError as e:
    print(f"find the number of error in case : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']}, masg : {i['msg']}")


print(">-<"*20)
#list senario
from typing import Annotated

from pydantic import BaseModel,PositiveInt,Field,ValidationError

probval = Annotated[float , Field(ge=0.0 , le=1.0 , allow_inf_nan=False)]

class checklist(BaseModel):
    request_id : str = Field(default=1,)
    class_prob : list[probval] = Field(min_length=2 , max_length=10)
    embeding: list[probval] = Field(min_length= 3, max_length= 6 , repr=False)
    '''repr is a function in field it should decide the variable is showing or not  when object is printed'''

#valid senario
n = checklist(request_id=10,class_prob=[0.2,0.3,0.4],embeding=[0.12,0.34,0.23])
print(n)
'''if we want to see the embedding variable '''
print(n.embeding)
print("-"*20)
#INVALID SENARIO

try:
    checklist(request_id=101,class_prob=[1.2,0.32,],embeding=[0.2])
except ValidationError as e:
    print(f"number of error in that case : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']}, masg : {i['msg']}")


print("> < "*10)
#strict and Frozen
'''
#strict
English: strict=True means Pydantic will not automatically convert one data type into another. The input must have the correct data type.

Marathi: strict=True केलं की Pydantic आपोआप एका data type ला दुसऱ्या data type मध्ये convert करणार नाही. तुला योग्य data type द्यावाच लागेल.
#forzen

English: frozen=True means you cannot modify the field value after creating the object.

Marathi: frozen=True म्हणजे एकदा object तयार झाला की त्या field ची value बदलता येणार नाही. म्हणजे एकदा सेट केलं की ते तसंच राहणार.

'''

from pydantic import BaseModel,ValidationError,Field

class checkfrozen(BaseModel):
    user_id: int  = Field(strict=True,frozen=True)
    value:int
# valid senario
s1 = checkfrozen(user_id=10,value="120")
print(s1)
'''
s1=checkfrozen(user_id=90)
print(s1)
#error

Traceback (most recent call last):
  File "S:\vs_code\github_repository\FastApi\Pydantic_2.py", line 112, in <module>
    s1=checkfrozen(user_id=90)
  File "S:\vs_code\.new_env\Lib\site-packages\pydantic\main.py", line 280, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for checkfrozen
value
  Field required [type=missing, input_value={'user_id': 90}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing'''
print("~"*20)
#invalid senario
try:
    checkfrozen(user_id="10",value="239")
except ValidationError as e:
    print(f"find the number of error : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']} , masg : {i['msg']}")


print("| |"*20)
#exclude 
'''
English: exclude=True hides a field from serialized output, but keeps it inside the Pydantic model.

Marathi: Field model मधून delete होत नाही; फक्त output मध्ये दिसत नाही.
'''

from pydantic import BaseModel,ValidationError,Field

class exc(BaseModel):
    user_name : str
    api_key : str = Field(exclude=True)

n = exc(user_name="san",api_key="abc1")

print(n)
print(n.api_key)
print(n.model_dump())

print("? ?"*20)

# print("~ "*20)

# print("*  *"*20)

#1. Create `UserSignup(username, password, confirm_password)` using `@field_validator` (password length `>= 8` and contains a digit) and `@model_validator(mode='after')` (matching passwords).

from pydantic import BaseModel, field_validator, model_validator

class UserSignup(BaseModel):
    username: str
    password: str
    confirm_password: str

    @field_validator('password')
    @classmethod
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError("Password must be at least 8 characters")

        if not any(char.isdigit() for char in v):
            raise ValueError("Password must contain a digit")

        return v

    @model_validator(mode='after')
    def match_passwords(self):
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")

        return self


user = UserSignup(
    username="ram",
    password="ram@987",
    confirm_password="ram@987"
)

print(user)
print("><"*30)
#2. Build a reusable `CleanTagList = Annotated[list[str], BeforeValidator(...)]` that splits a comma-separated string into lowercase, stripped, deduplicated tags.


from typing import Annotated
from pydantic import BaseModel, BeforeValidator

def clean_tags(v):
    if isinstance(v, str):
        tags = v.split(",")

        tags = [tag.strip().lower() for tag in tags]

        return list(dict.fromkeys(tags))

    return v


CleanTagList = Annotated[
    list[str],
    BeforeValidator(clean_tags)
]


class Product(BaseModel):
    tags: CleanTagList


p = Product(tags=" Python, AI, python, ML, AI ")

print(p)
print(">>"*20)
#3. Create `PredictionLog(label: str, confidence: float | None = None)` with `@field_serializer('confidence', when_used='json-unless-none')` rounding to 3 decimals.
from pydantic import BaseModel, field_serializer,SecretStr,model_validator,SerializationInfo,model_serializer

class PredictionLog(BaseModel):
    label: str
    confidence: float | None = None

    @field_serializer(
        'confidence',
        when_used='json-unless-none'
    )
    def round_confidence(self, v):
        return round(v, 3)


p = PredictionLog(
    label="Positive",
    confidence=0.987654
)

print(p.model_dump())
print(p.model_dump(mode='json'))
print(p.model_dump_json())

print(">->"*20)