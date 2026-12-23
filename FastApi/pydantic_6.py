
from pydantic import BaseModel,field_validator,ValidationError
# from pydantic import (
#     BaseModel,
#     field_validator,
#     model_validator,
#     ValidationError
# )
# 1.field_validator(mode="before") default it is before

# English definition: A field validator with mode="before" runs before Pydantic validates the field's data type.

# मराठी: एखाद्या specific field ची actual type validation होण्याच्या आधी data तपासणे किंवा त्यात बदल करणे.
# # 
#field valdaetor after by default
#field validator (after)

class simplestu(BaseModel):
    name : str

    @field_validator("name")
    @classmethod
    def clean_name(cls ,v:str)->str:
        v = v.strip().title()
        if not v:
            raise ValueError("name can not be empty")
        return v

s = simplestu(name="  sanket kolte  ")
print(s)

#iivalid senario
try:

    # s1 = simplestu(name="  ") 
    s2 = simplestu(name=1233)
except ValidationError as e:
    print(e.errors()[0]["msg"])


print("-"*30)
#multiple field

class multifield(BaseModel):
    name : str
    email : str

    @field_validator("name")
    @classmethod
    def clean_name(cls , v:str)->str:
        v = v.strip().title()
        if not v:
            raise ValueError("name must be string")
        return v

    @field_validator("email")
    @classmethod
    def check_email(cls,v:str)->str:
        v = v.strip().lower()
        if not v.endswith("company.com"):
            raise ValueError("email is in string formate ")
        return v

t = multifield(name=" sanket prashant kolte  ",email="    sank@company.com")
print(t)

#invalid seanrio
try:
    # t1 = multifield(name="  s",email="  sank")
    t2 = multifield(name=123,email="snnnn@company.com")
except ValidationError  as e:
    print(e.errors()[0]["msg"])

print("~|~"*20)

#field validator(before)
#multi parameter

class manyfiled(BaseModel):
    name : str
    email : str

    @field_validator("name",mode="before")
    @classmethod
    def clean_names(cls,k:str)->str:
        k = k.strip().title()
        if not k:
            raise ValueError("name should be string only")
        return k

    @field_validator("email",mode="before")
    @classmethod
    def cheking_mail(cls,v:str)->str:
        v = v.strip().lower()
        if not v.endswith("company.com"):
            raise ValueError("email.should be stringggg")
        return v

a = manyfiled(name=" sanket",email="   mail@company.com")
print(a)

try:
    # a1 = manyfiled(name="  kolte  ",email="as@.com")
    a2 = manyfiled(name="s  ",email="123")
except ValidationError as e:
    print(e.errors()[0]["msg"])

print("->"*20)


#field validator
from typing import Any
class item(BaseModel):
    price : float

    @field_validator("price",mode="before")
    @classmethod
    def clean_price(cls,m:Any)->Any:
        if isinstance(m,str): #isinstance is check the m variable is string or not it gives output in true or false
            m = m.replace("$","").replace(",","").strip()
        return m

B = item(price="$12.30")
print(B)

#invalid senario

try:
    b1 = item(price="")
except ValidationError as e:
    print(e.errors()[0]["msg"])

# c="sanket"
# print(isinstance(c,int))


print("---"*20)
#mode = Wrap

class check_weap(BaseModel):
    age : int
    @field_validator("age",mode="wrap")
    @classmethod
    def clean(cls,v:Any,handler)->Any:
        print(type(v))
        print("1.before handler : ",repr(v))
        print(type(v))
        try:
            result = handler(v)
        except ValidationError:
            print("->handler faild !USING fallback18.")
            return 18
        print(" 2.After_handler",result)
        print(type(result))
        return result

k = check_weap(age="21")
print(k)
#invalid seanrio
k1 = check_weap(age="unknown")
print(k1)

print("->"*20)
#validateinfo

from pydantic import BaseModel,Field,ValidationError,ValidationInfo,field_validator

class val(BaseModel):
    min_price : float = Field(ge=0)
    max_price : float

    @field_validator("max_price")
    @classmethod
    def check_val(cls,v:float,info:ValidationInfo)->float:
        if "min_price" in info.data and v < info.data["min_price"]:
            raise ValueError(f"{info.field_name} cannot be less than min_price")
        return v

print(val(min_price="100.12",max_price="200.21"))
#invalid senario

try:
    val(min_price="120",max_price="20")
except ValidationError as e:
    print(e.errors()[0]["msg"])

print("-><-"*20)

#model_validator
from pydantic import BaseModel,Field,model_validator,ValidationError,field_validator
from datetime import datetime,date
from typing import Self,Annotated

class model_val(BaseModel):
    start : date
    end : date

    @model_validator(mode="after")
    def check_val(self) ->Self:
        if self.end < self.start:
            raise ValueError("start date will be greater than the end date")
        return self

l=model_val(start="2026-12-25",end="2026-12-31")
print(l)

# invalid senario

try:
    model_val(start="2026-12-21",end="2025-12-12")
except ValidationError as e:
    print(e.errors()[0]["msg"])

print("<>>><<"*20)

#model validate(mode="before")

class val_mode(BaseModel):
    prompt : str

    @model_validator(mode="before")
    @classmethod
    def map_values(cls,data:Any)->Any:
        if isinstance(data, dict)  and "question" in data and "prompt"not in data:
            return {**data,"prompt":data["question"]}
        return data

print(val_mode(question="explain fastapi"))

print("====>"*10)
#reusable functional variable
#before and after validator
from pydantic import BaseModel,BeforeValidator,AfterValidator,ValidationError,field_serializer,PlainSerializer,WrapSerializer,model_serializer,SecretStr,SerializationInfo
def curr(v:Any)->Any:
    return v.replace("$","").replace(",","").strip()if isinstance(v,str)else v

rupee_validate = Annotated[
    float,
    BeforeValidator(curr),
    AfterValidator(lambda x:round(x,2))

]

class invoice(BaseModel):
    price : rupee_validate
    item : str

print(invoice(price="$231.234 ",item="laptop"))
print(":-:"*20)

#serializer

#field_serialization


class examscore(BaseModel):
    student : str
    marks : float


    @field_serializer("marks",when_used="json")
    def valid(self,v:float)->float:
        return round(v,2)


u = examscore(student="ram",marks=90.827327)
print(u.model_dump())
print(u.model_dump_json())
print(u.model_dump(mode="json"))

print("===5=======>>>>"*5)
#plain serializer

froma = Annotated[
    rupee_validate,
    PlainSerializer(lambda x:f"${x:.2f}",when_used="json")
]

class bill(BaseModel):
    amount : froma

k = bill(amount="232.312")

print(k.model_dump())
print(k.model_dump(mode="json"))

print(k.model_dump_json())
print("~$~"*20)
#plain other example

class plsain(BaseModel):
    name : str

    @field_serializer("name",mode="plain")
    def check(self,value):
        return f"{value}  year old"


c = plsain(name="sanket")
print(c.model_dump())

print("{ }"*20)




from pydantic import BaseModel,BeforeValidator,AfterValidator,ValidationError,field_serializer,PlainSerializer,WrapSerializer,model_serializer,SecretStr,SerializationInfo

#
class Safe(BaseModel):
    provider : str
    apikey : SecretStr
    fallback : str | None = None

    @model_serializer(mode="wrap")
    def check(self,handler,info:SerializationInfo)->dict:
        data = handler(self)
        if info.mode =="json" and "provider" in data:
            data["provider"] = data["provider"].upper()
        return data
n = Safe(provider="gpt-4",apikey="sce-rate")

print("python output",n.model_dump(exclude={"apikey"},exclude_none=True))

print("--"*10)

print("json mode : ",n.model_dump(mode="json",exclude={"apikey"},exclude_none=True))

"""
1. Create `UserSignup(username, password, confirm_password)` using `@field_validator` (password length `>= 8` and contains a digit) and `@model_validator(mode='after')` (matching passwords).
2. Build a reusable `CleanTagList = Annotated[list[str], BeforeValidator(...)]` that splits a comma-separated string into lowercase, stripped, deduplicated tags.
3. Create `PredictionLog(label: str, confidence: float | None = None)` with `@field_serializer('confidence', when_used='json-unless-none')` rounding to 3 decimals.
"""

ss = "12a3"
print(ss.isdigit())


# 1. Create `UserSignup(username, password, confirm_password)` using `@field_validator` (password length `>= 8` and contains a digit) and `@model_validator(mode='after')` (matching passwords).

from pydantic import BaseModel,field_validator,model_validator

class usersignup(BaseModel):
    username : str
    password : str
    confirm_password : str

    @field_validator("password")
    @classmethod
    def val(cls,s):
        if len(s) < 8 and s.isdigit():
            raise ValueError("password length is gerater than 8 or password contains digit")
        return s

    @model_validator(mode="after")
    def match(self):
        if self.password != self.confirm_password:
            raise ValueError("password not match")
        return self

k = usersignup(username="ram",password="ram@098",confirm_password="ram@098")

print(k)

#invalid senario

try:
    
    usersignup(username="sham",password="sam",confirm_password="sham@098")
except ValidationError as e:
    print(e.errors()[0]["msg"])




print("->>>>-<<<<"*10)

# 2. Build a reusable `CleanTagList = Annotated[list[str], BeforeValidator(...)]` that splits a comma-separated string into lowercase, stripped, deduplicated tags.

class sep(BaseModel):
    tag : cleantaglist

def clean(s):
    if isinstance(s, str):
        tags = s.split(",")
        clean_list = []
        for tag in tags:
            tag = tag.strip().lower()
            if tag not in clean_list:
                clean_list.append(tag)
        return clean_list


cleantaglist =Annotated[list[str],BeforeValidator(clean)]

p = sep(tag="  SANKET  ,PRashant,KOLTE")
print(p)

print("$-$>$~$"*10)
# 3. Create `PredictionLog(label: str, confidence: float | None = None)` with `@field_serializer('confidence', when_used='json-unless-none')` rounding to 3 decimals.

from pydantic import BaseModel,ValidationError,field_serializer

class predictionLog(BaseModel):
    label : str
    confidence : float | None = None


    @field_serializer("confidence",when_used="json-unless-none")
    def roundd(self,s):
        return round(s,3)


v = predictionLog(label="gpt-4",confidence=1.33902)

print(v.model_dump())
print(v.model_dump(mode="json"))
print(v.model_dump_json())


