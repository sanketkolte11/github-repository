from pydantic import BaseModel,ValidationError
from uuid import UUID
from datetime import date

class stu(BaseModel):
    name : str
    id : UUID
    dob : date
    gpa : float

#input as dict
raw_data = {
    "name": "ram",
    "id"  :"d15782d9-3d8f-4624-a88b-c8e836569df8",
    "dob" : "2026-04-08",
    "gpa" : "3.8"
}
print(type(raw_data))
s1 = stu.model_validate(raw_data)
'''Simple English: We use model_validate() when our input data is already in Python format, such as a dictionary.

मराठी: जेव्हा आपल्याकडे डेटा Python dictionary स्वरूपात असतो, तेव्हा तो validate करून Pydantic model object तयार करण्यासाठी model_validate() वापरतो.'''
print(s1)
print(type(s1))
print(">"*20)

#input as json
raw_json = '''{
            "name": "sham",
            "id"  :"d15782d9-3d8f-4624-a88b-c8e836569df8",
            "dob" : "2000-09-20",
            "gpa" : "10.0"
            }'''

print(type(raw_json))
s2 = stu.model_validate_json(raw_json)
'''Simple English: We use model_validate_json() when our input data is in JSON string format.

मराठी: जेव्हा आपल्याकडे डेटा JSON string स्वरूपात असतो, तेव्हा त्याला validate करून Pydantic model object तयार करण्यासाठी model_validate_json() वापरतो.'''
print(s2)
print(type(s2))

raw_json1 = '{"name": "sham","id"  :"d15782d9-3d8f-4624-a88b-c8e836569df8","dob" : "2000-09-20","gpa" : "10.0"}'
print(type(raw_json1))
print("<<<"*15)
#expporting data for llm

py_dict = s1.model_dump()
print(py_dict)
print(type(py_dict))

print(py_dict["dob"])

print("| |"*20)

safe_json = s1.model_dump(mode="json")
print(safe_json)
print(type(safe_json["dob"]))

print("3-4"*10)
#normal json formate
json_text = s1.model_dump_json()
print(json_text)

#pretty json formate
json_text1 = s1.model_dump_json(indent=4)
print(json_text1)

print("~|~"*15)


#Filetring Export

from pydantic import BaseModel,SecretStr

class userpro(BaseModel):
    username : str
    email : str
    role : str = "student"
    bio : str | None = None
    phone : str | None = None

u1 = userpro(username="ram",email="ram21@gmail.com")
print(u1)

print(u1.model_dump(include={"username","bio","role"}))
print(u1.model_dump(exclude={"role"}))
print(u1.model_dump(exclude_none=True))
print(u1.model_dump(exclude_defaults=True))
print(u1.model_dump(exclude_unset=True))
'''exclude unset --exclude attribute 
gives only that attribute and value that was given when object is created
'''



print(" < - >"*15)

#usiing secretstr
from pydantic import BaseModel,SecretStr

class userpro(BaseModel):
    username : str
    email : SecretStr
    role : str = "student"
    bio : SecretStr | None = None
    phone : str | None = None

u2= userpro(username="ram",email="ram21@gmail.com",bio="xyz")
print(u2)
print(u2.model_dump(include={"username","bio","email"}))

print()
print(u2.model_dump(exclude_unset=True))
print()
print(u2.model_dump(exclude_none=True))
print()
print(u2.model_dump(exclude_defaults=True))

print(u2.model_dump_json(exclude_none=True))

print(type(u2.email))

print("! ? |"*15)


#reading json file
from pydantic import BaseModel,TypeAdapter
'''1. What is TypeAdapter?
Simple English definition:

TypeAdapter is a Pydantic class that allows us to validate, serialize, and generate JSON schemas for Python data types without creating a BaseModel class.

मराठीत समजून घेऊ:

समजा आपल्याकडे List, Dictionary किंवा दुसऱ्या कोणत्याही Python type मधला डेटा आहे. तो validate करण्यासाठी प्रत्येक वेळी BaseModel ची class बनवायची गरज नाही. आपण TypeAdapter वापरून थेट त्या data type वर validation करू शकतो.'''
from uuid import UUID
from datetime import date
from pathlib import Path


class studrecord(BaseModel):
    id : UUID
    name : str
    date_of_birth : date
    gpa : float
    course : str | None = None
    department : str
    fees_paid : bool

#reading jason file
read  = Path(r"S:\vs_code\github_repository\FastApi\data\practice_data.json").read_text()

print(read)


stud_adapt = TypeAdapter(list[studrecord])#only validate  the data 
student = stud_adapt.validate_json(read)#serialize the data
print(student)
print("123"*10)
#extract useing for loop
for i in student:mode
    print(f"name : {i.name} , couser : {i.course}")

print("| _ |"*20)
#nested model

from pydantic import BaseModel

class address(BaseModel):
    city : str
    pincode : int

class stud(BaseModel):
    name : str
    address : address

s = stud(name="ram",address={"city":"mku","pincode":443101})
print(s)
print(s.address.city)
print(s.model_dump())
print(s.model_dump(exclude={"address":{"city"}}))

print(" **  "*20)
#using nested list[dict]

class orderitem(BaseModel):
    name : str
    price : float
    internal_price : float

class order(BaseModel):
    customer : str
    item : list[orderitem]

o= order(customer="ram",item=[{"name":"kindrjoy","price":50.2,"internal_price":40.2},
{"name":"vim","price":15.6,"internal_price":14.4}])
print(o)

print(o.model_dump())
print(o.model_dump(exclude={"item":{"__all__":{"internal_price"}}}))

marks = 