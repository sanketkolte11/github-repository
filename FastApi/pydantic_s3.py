#LIteral
from pydantic import BaseModel,ValidationError
from typing import Literal

class check(BaseModel):
    name : str
    mode : Literal["online","offiline"]

c1 = check(name="ram",mode="online")
print(c1)

#invalid senario
try:
    check(name="sham",mode="abc")
except ValidationError as e:
    print(f"number of error : {e.error_count()}")
    for  i in e.errors():
        print(f"field : {i['loc']},masg : {i['msg']}")

print("_"*20)
###
#strenum'''if work only on string on class we use strenum'''

from pydantic import BaseModel,ValidationError
from enum import StrEnum

class fees(StrEnum):
    PAID = "paid"
    PENDING = "pending"
    FAILED = "failed"

class stu(BaseModel):
    name : str
    status : fees

#valid
s1 = stu(name="sham",status=fees.PAID)
print(s1)
s2 = stu(name="ram",status="pending")
print(s2)
#inavlid
try:
    stu(name="kamal",status="pqr")
except ValidationError as e:
    print(f"number of error : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']}, masg : {i['msg']}")

print(">"*20)
#validate uuid

from uuid import UUID
from pydantic import BaseModel,ValidationError

class val(BaseModel):
    id : UUID
    name : str

#valid
v1 = val(id="d15782d9-3d8f-4624-a88b-c8e836569df8",name='sham')
print(v1)

#invalid senario
try:
    val(id="23sdf",name="rm")
except ValidationError as e:
    print(f"number of error : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']}, masg : {i['msg']}")

print("<<"*20)

#pastdate in pydantic
from pydantic import BaseModel,ValidationError,PastDate
from datetime import date

class person(BaseModel):
    name : str
    date : PastDate

p1 = person(name="ram",date="2024-10-30")
print(p1)


#invalid senario
try:
    person(name="rm",date="2027-11-12")
except ValidationError as e:
    print(f"number of error : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']}, masg : {i['msg']}")

print("| -"*20)

#future date

from pydantic import BaseModel,ValidationError,FutureDate
from datetime import date

class person(BaseModel):
    name : str
    date : FutureDate

p1 = person(name="ram",date="2029-10-30")
print(p1)


#invalid senario
try:
    person(name="rm",date="2021-11-12")
except ValidationError as e:
    print(f"number of error : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']}, masg : {i['msg']}")
print(": ?"*20)
#
###awaredatetime in pydantic
from pydantic import BaseModel,ValidationError,AwareDatetime
from datetime import date

class validationdate(BaseModel):
    name : str
    date : AwareDatetime

k1 = validationdate(name="ram",date="2026-12-02T18:00:00+05:30")
print(k1)

#invalid senario
try:
    validationdate(name="rm",date="2026-12-02T18")
except ValidationError as e:
    print(f"number of error : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']}, masg : {i['msg']}")


print("/ - /"*15)
##
from datetime import datetime,timedelta,UTC

print(datetime.now(UTC)+timedelta(hours=5,minutes=30))
print("\ \ "*15)

##secretestr

from pydantic import BaseModel,ValidationError,SecretStr

class loginsec(BaseModel):
    name : str
    password : SecretStr

l1 = loginsec(name="ram",password="234sndfn")
print(l1)
print(l1.password.get_secret_value())

print("<->"*15)

##http url validate

from pydantic import BaseModel,ValidationError,HttpUrl

class userlog(BaseModel):
    name : str
    website : HttpUrl

#valid senario
log = userlog(name="ram",website="http://www.google.com")
print(log)

#invalid senario
try:
    userlog(name="sham",website="www.google.com")
except ValidationError as e:    
    print(f"number of error : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']}, masg : {i['msg']}")

#invalid senario
try:
    userlog(name="kamal",website="google.com")
except ValidationError as e:
    print(f"number of error found : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']} , masg : {i['msg']}")




print("\\"*20)

#email validation 

'''emailstr'''
from pydantic import BaseModel,ValidationError,EmailStr

class emcheck(BaseModel):
    name : str
    email : EmailStr

#valid senario
e1 = emcheck(name="ram",email="ram213@gmail.com")
print(e1)

#invalid senario
try:
    emcheck(name="shm",email="rm.com")
except ValidationError as e:
    print(f"number of error : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']}, masg : {i["msg"]}")

print("~|~"*15)

#filepath

from pydantic import BaseModel,ValidationError,FilePath

class loder(BaseModel):
    file : FilePath

fl = loder(file=r"S:\vs_code\github_repository\FastApi\pydantic_practice_01.py")

print(fl)

#invalid senario

try:
    loder(file = r"new\pydantic_practice_01.py")
except ValidationError as e:
    print(f"number of error :{e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']}, masg :{i['msg']}")


#Bytesize :

from pydantic import BaseModel,ValidationError,ByteSize

class byt(BaseModel):
    size : ByteSize

r1 = byt(size="6GB")
print(r1)

print(r1.size.human_readable())

gb=6000000000

gib = gb / (1024 **3)

print(gib)


print("<<<<<>>>>>"*10)

#json

from pydantic import BaseModel,ValidationError,Json

class configg(BaseModel):
    setting : Json[dict[str,int]]

vall = '{"age":10,"class":8,"batch":23}'

new = configg(setting=vall)
print(new)

try:
    configg(setting={"class":2.2,"match":"23"})
except ValidationError as e:
    print(f"number of error : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']}, masg : {i['msg']}")

raw_records = [
    {"name": "  ram patil  ", "score": 82},
    {"name": "SHYAM JOSHI ", "score": 45},
    {"name": "  geeta rao", "score": 91},
    {"name": "arjun ", "score": 59},
]

'''1.Using a list comprehension (or dictionary comprehension inside a list comprehension), build passed_students containing only students with score >= 60, where each "name" is stripped of extra whitespace and converted to Title Case ("Ram Patil").'''



'''2.Write a function average_score(records: list[dict]) -> float that returns the average score of a list of records, and safely handles an empty list [] using try / except ZeroDivisionError (returning 0.0).'''

def average_score(record : list[dict]) -> float:
    try:
        t= sum(student["score"] for student in record )
        avg = t /len(record)
        print(avg)
    except ZeroDivisionError as e:
        print(e)





'''3.Print passed_students, average_score(passed_students), and average_score([]).'''

average_score(raw_records)
average_score([])