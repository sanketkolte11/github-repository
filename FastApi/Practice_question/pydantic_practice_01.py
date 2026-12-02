"""
PYDANTIC PRACTICE WORKSHEET
30 hands-on questions: Basic, Medium, Hard, and Company Scenarios

Based on the topics in your Pydantic practice:
- BaseModel and type validation
- Strict and lax validation
- Required, nullable, and optional fields
- Defaults, default_factory, and validate_default
- Field constraints and Decimal
- Annotated, StringConstraints, and regular expressions
- List constraints and PositiveInt
- ValidationError and errors()
- repr, frozen, and exclude

HOW TO USE THIS FILE
1. Open this file in VS Code.
2. Read one question at a time.
3. Write your solution below each TODO.
4. Run the file after completing each question.
5. Test both valid and invalid inputs.
6. Do not look for solutions immediately. First try independently.

Install Pydantic if needed:
    python -m pip install "pydantic>=2"

Note:
- This worksheet uses Pydantic v2.
- Questions are intentionally provided without complete solutions.
- For questions asking you to catch ValidationError, print error_count()
  and loop through errors() to display loc, type, and msg.
"""

from decimal import Decimal
from datetime import datetime, UTC
from uuid import UUID, uuid4
from typing import Annotated

from pydantic import (
    BaseModel,
    Field,
    ValidationError,
    ConfigDict,
    PositiveInt,
    StringConstraints,
)


# ============================================================
# BASIC LEVEL — QUESTIONS 1 TO 10
# ============================================================

# Q1. Student Registration
# Create a Student model with:
#   name: str
#   age: int
#   marks: float
# Create one valid student object and print it.
# Then try passing age as "21" and observe whether Pydantic converts it.
# TODO: Write your code below.

from pydantic import BaseModel

class student(BaseModel):
    name : str
    age : int
    marks : float

stu = student(name="sanket",age=23,marks=87.9)
print(stu)
stu2 = student(name="ram",age="21",marks=67.9)
print(stu2)
print("-"*20)


# Q2. Strict Integer Validation
# Create a model named StrictEmployee.
# Add age: int using Field(strict=True).
# Test these inputs separately:
#   age=25
#   age="25"
# Catch and print ValidationError for the invalid input.
# TODO: Write your code below.
from pydantic import BaseModel,Field

class val(BaseModel):
    name : str
    age : int = Field(strict=True)

c = val(name="sanket",age=23)
print(c)

#c1 = val(name="sham",age="25")
#print(c1)
'''
it gives an error because
pydantic_core._pydantic_core.ValidationError: 1 validation error for val
age
  Input should be a valid integer [type=int_type, input_value='25', input_type=str]
'''
print("~"*20)

# Q3. Model-Wide Strict Mode
# Create a model named StrictProduct using ConfigDict(strict=True).
# Fields:
#   product_id: int
#   price: float
#   name: str
# Test one input with correct Python types and another with strings
# for product_id and price. Observe the validation results.
# TODO: Write your code below.
from pydantic import BaseModel,ConfigDict,Field

class strictproduct(BaseModel):
    model_config = ConfigDict(strict=True)
    product_id :int 
    price : float 
    name : str 

p = strictproduct(product_id = 123,price=220.1,name="asda")
print(p)
# p1=strictproduct(product_id ="342",price= "23",name="dfew")
# print(p1)error
'''pydantic_core._pydantic_core.ValidationError: 2 validation errors for strictproduct
product_id
  Input should be a valid integer [type=int_type, input_value='342', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/int_type
price
  Input should be a valid number [type=float_type, input_value='23', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/float_type'''
print("> >"*10)



# Q4. Required Fields
# Create a Course model with:
#   course_id: int
#   course_name: str
# Try creating an object with only course_id.
# Catch ValidationError and print the number of errors and their details.
# TODO: Write your code below.

from pydantic import BaseModel,Field,ValidationError
class coursemodel(BaseModel):
    course_id : int
    course_name : str

try:
    coursemodel(course_id=123)
except ValidationError as e:
    print(f"number of error found in case : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']}, type : {i['type']},masg : {i['msg']}")

print("< > "*10)


# Q5. Nullable but Required
# Create a UserProfile model with:
#   user_id: int
#   middle_name: str | None
# Test:
#   a) middle_name is not supplied
#   b) middle_name=None
#   c) middle_name="Kumar"
# Explain in comments which cases are valid.
# TODO: Write your code below.

from pydantic import BaseModel

class userprofile(BaseModel):
    user_id : int
    middle_name : str | None  #pipe operator uninon operator

# u = userprofile(user_id=123)
# print(u)# first condition gives an error
u1 = userprofile(user_id=234,middle_name=None)
print(u1)
u2 = userprofile(user_id=679,middle_name="kumar")
print(u2)
'''two condition will valid and 1st condition is not valid'''

# Q6. Optional and Non-Nullable
# Create an Employee model with:
#   employee_id: int
#   department: str = "IT"
# Test creating an object without department and with department=None.
# Observe the difference.
# TODO: Write your code below.

from pydantic import BaseModel

class Employee(BaseModel):
   employee_id : int
   department : str = "IT"

e = Employee(employee_id=3123,department="production")
print(e)
# e1 = Employee(employee_id=23,department=None)
# print(e1)
'''e1 give errror'''
print("<-"*30)


# Q7. Optional and Nullable
# Create a Customer model with:
#   customer_id: int
#   phone_number: str | None = None
# Test the model when phone_number is:
#   a) not supplied
#   b) None
#   c) "9876543210"
# TODO: Write your code below.
from pydantic import BaseModel

class cust(BaseModel):
    customer_id : int
    phone_number : str | None = None

c = cust(customer_id=234)
print(c)
c1 = cust(customer_id=34,phone_number=None)
print(c1)
c2 = cust(customer_id=342,phone_number="2348347578")
print(c2)
print("||"*23)


# Q8. Field Description and Required Input
# Create an APIRequest model with:
#   request_text: str, with a Field description
#   user_id: int, explicitly required using Field(...)
#   note: str | None, defaulting to None and with a description
# Create a valid object and print it.
# TODO: Write your code below.
from pydantic import BaseModel,Field

class apireq(BaseModel):
    request_text : str =Field(description="give the text request")
    user_id : int =Field(...,description="user_id is mendatory")
    note : str | None =Field(default=None,description="note is not mendatory")

re=apireq(request_text="234",user_id=243)
print(re)
print(">- "*30)

# Q9. Default Factory for Lists
# Create a ShoppingCart model with:
#   user_id: int
#   items: list[str] using Field(default_factory=list)
# Create two carts without supplying items.
# Add an item to the first cart and prove that the second cart stays empty.
# TODO: Write your code below.
from pydantic import BaseModel,Field

class shoppingcart(BaseModel):
    user_id : int
    items : list[str] = Field(default_factory=list)

s1 = shoppingcart(user_id=23)
s2 = shoppingcart(user_id=453)
print(s1)
print(s2)
s1.items.append("tomato")
print(s1)
print(s2)

print("-<-"*23)

# Q10. Validation Errors
# Create a Product model with:
#   product_id: int
#   name: str
#   price: float
# Pass invalid values for at least two fields.
# Catch ValidationError and print:
#   e.error_count()
#   each error's loc, type, and msg
# TODO: Write your code below.
from pydantic import ValidationError,BaseModel

class product(BaseModel):
    product_id : int
    name : str
    price : float
try:
    product(product_id="sdf",name=2348,price="234sdf")
except ValidationError as e:
    print(f"number of error in that case :{e.error_count()}")
    for i in e.errors():
        print(f"field : {i["loc"]}, type : {i["type"]}, masg : {i['msg']}")

print("_"*30)
# ============================================================
# MEDIUM LEVEL — QUESTIONS 11 TO 20
# ============================================================

# Q11. Numeric Field Constraints
# Create a TrainingConfig model with:
#   experiment_id: int, greater than 0 and at most 5000
#   batch_size: int, greater than 0 and a multiple of 8
#   learning_rate: float, greater than 0 and at most 1
# Test one valid and at least three invalid combinations.
# TODO: Write your code below.

from pydantic import BaseModel,Field,ValidationError

class tranning(BaseModel):
    experiment : int =Field(gt=0 ,le=5000)
    batch_size : int = Field(gt=0,multiple_of=8)
    learning_rate : float = Field(gt=0 ,le=1)

t = tranning(experiment=1,batch_size=16,learning_rate=0.2)
print(t)
# t2 = tranning(experiment=9000,batch_size=34,learning_rate=1.3)
# print(t2)#gives error 
print("~ | `"*10)




# Q12. Decimal Budget Validation
# Create a ProjectBudget model with:
#   budget: Decimal
# The budget must be greater than 0, have at most 9 total digits,
# and at most 2 decimal places.
# Test values such as Decimal("12500.50"), Decimal("-10.00"),
# and Decimal("12345678.999").
# TODO: Write your code below.
from pydantic import BaseModel,ValidationError,Field
from decimal import Decimal

class project(BaseModel):
    budget : Decimal = Field(gt=0 ,max_digits=9,decimal_places=2)

d = project(budget="12500.50")
print(d)
# d1 = project(budget="-10.00")
# print(d1)
# d2 = project(budget="12345678.999")
# print(d2)
print(" . "*20)

# Q13. Clean Text Using StringConstraints
# Create an Annotated string type named CleanName.
# Requirements:
#   - Remove whitespace from the beginning and end.
#   - Minimum length: 2
#   - Maximum length: 30
#   - Convert text to uppercase.
# Use it in an Employee model and test "  sanket  " and " A ".
# TODO: Write your code below.
from pydantic import StringConstraints,BaseModel
from typing import Annotated

cleanname = Annotated[str,StringConstraints(strip_whitespace=True,to_upper=True)]

class ann(BaseModel):
    requ : cleanname = Field(min_length=2,max_length=30)

c = ann(requ=" sanket  ")
print(c)
print("> "*20)


# Q14. Roll Number Using Regular Expression
# Create an Annotated string type for a roll number.
# Requirements:
#   - 2 to 5 English letters
#   - A hyphen
#   - Exactly 3 digits
#   - Ignore surrounding whitespace by stripping it
# Use pattern: ^[A-Za-z]{2,5}-\d{3}$
# Test: "ab-123", "ABCDE-999", "A-12", and "abcdef-123".
# TODO: Write your code below.
from pydantic import BaseModel,StringConstraints,ValidationError
from typing import Annotated

check = Annotated[str , StringConstraints(strip_whitespace=True,pattern="^[A_Za_z]{2,5}-\d{3}$")]

class regr(BaseModel):
    req : check
try:
    j = regr(req="ab=123")
    print(j)
    j1 = regr(req="ABCDE-999")
    print(j1)
    j2 = regr(req="A-12")
    print(j2)
    j3 = regr(req="abcdef-123")
    print(j3)
except ValidationError as e:
  print(f"number of error :{e.error_count()}")
  for i in e.errors():
      print(f"field : {i['loc']}, type : {i['type']} , masg : {i['msg']}")


print("->- "*20)



# Q15. List Length and Item Validation
# Create a Prediction model with:
#   request_id: PositiveInt
#   probabilities: list of floats
# Every probability must be between 0 and 1 inclusive.
# The list must contain at least 2 and at most 10 values.
# Use Annotated and Field for item validation.
# Test valid and invalid lists.
# TODO: Write your code below.

from pydantic import BaseModel,Field,PositiveInt,ValidationError
from typing import Annotated

probval = Annotated[float , Field(ge=0,le=1)]

class newn(BaseModel):
    request_id : PositiveInt
    probabilities : list[probval] = Field(min_length=2,max_length=10)

cd1 = newn(request_id=23,probabilities=[0.23,0.182,0.234])

print(cd1)

try:
    newn(request_id=-12,probabilities=[12.23])
except ValidationError as e:
    print(f"number of errror in case : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']}, masg : {i['msg']}")


print("--"*10)

# Q16. Hide a Field from Object Representation
# Create an APIConfig model with:
#  app_name: str
#   secret_key: str, using Field(repr=False)
# Create an object and print:
#   the object
#   the secret_key attribute
#   model_dump()
# Write a comment explaining what repr=False changes and what it does not.
# TODO: Write your code below.

from pydantic import BaseModel,Field

class apiconfig(BaseModel):
    app_name : str
    secret_key : str = Field(repr=False)

nk1 = apiconfig(app_name="subway",secret_key="asds")
print(nk1)
print(nk1.secret_key)
print(nk1.model_dump())#if we use repr=Fasle and we use the model_dump()it will shown in json formATE/dictinory formate ,repr only help us to does not show that attribute and value in output
'''
repr=False does not shows in  output
'''


print("-\-"*20)

# Q17. Exclude a Field from Serialization
# Create a LoginResponse model with:
#   username: str
#   access_token: str = Field(exclude=True)
#   email: str
# Print the object, access_token, model_dump(), and model_dump_json().
# Explain in a comment why exclude=True is not the same as repr=False.
# TODO: Write your code below.

from pydantic import Field,BaseModel

class loginresponce(BaseModel):
    username : str
    access_token : str = Field(exclude=True)
    email : str

k = loginresponce(username="rajuu",access_token="asdbad",email="raju123@gmail.com")
print(k)
print(k.access_token)
print(k.model_dump())

print("#-"*20)

# repr=False hides the field when we print the Pydantic object,
# but the field is still included in model_dump().

# exclude=True hides the field from model_dump() and model_dump_json(),
# but the field is still visible when we print the object.

# Both fields can still be accessed using the object.attribute.


# Q18. Frozen Field
# Create an Account model with:
#   account_id: int using Field(frozen=True)
#   balance: float
# Create an object, then try to change account_id.
# Catch and display the resulting exception.
# Also try changing balance and observe the difference.
# TODO: Write your code below.

from pydantic import BaseModel,Field

class account(BaseModel):
    accoount_id : int = Field(frozen=True)
    balance : float

g = account(accoount_id=234,balance=23.1)
print(g)
# g=account(accoount_id =123)
# print(g)"forzen will work only on object creat time if we change after object creation it will not be edit it gives an error"
print(">--"*15)


# Q19. Validate Default Values
# Create a Server model with:
#   port: int = Field(default="8000", validate_default=True)
#   server_name: str = "localhost"
# Create an object without passing port and inspect its type.
# Then change the default port to an invalid value and observe the error.
# TODO: Write your code below.

from pydantic import BaseModel,Field,ValidationError

class server(BaseModel):
    port : int = Field(default="8000",validate_default=True)
    server_name : str = "localhost"

se1 = server(server_name="zapyrus")
print(se1)

try:
    server(port=12.3)
except ValidationError as e:
    print(f"number of errror count : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']}, type : {i['type']}, masg : {i['msg']}")



print("|- "*15)
# Q20. Error Analysis with Multiple Constraints
# Create a Registration model with:
#   username: string, stripped, uppercase, length 3 to 15
#   age: int, between 18 and 60 inclusive
#   email: str
#   password: str, minimum length 8
# Test an input that breaks at least three rules.
# Print the total error count and each error's field, type, and message.
# TODO: Write your code below.

from pydantic import ValidationError,BaseModel,Field,StringConstraints
from typing import Annotated


cons = Annotated[str , StringConstraints(strip_whitespace=True,to_upper=True)]

class Registration(BaseModel):
    username : cons = Field(min_length=3 , max_length=15)
    age : int = Field(ge=18 ,le=60)
    email : str
    password : str = Field(min_length=8)

#valid
r1 = Registration(username="  kamal ",age=45,email="kamal2123@gmail.com",password="1234567890")
print(r1)
#invalid

try:
    Registration(username=12332,age=90,email=1237899,password="12")
except ValidationError as e:
    print(f" number of error found in that case : {e.error_count()}")
    for i in e.errors():
        print(f"field : { i['loc']}, type : {i['type']} , masg : {i['msg']}")

print("--<"*15)
# ============================================================
# HARD LEVEL — QUESTIONS 21 TO 25
# ============================================================

# Q21. Combined ML Training Configuration
# Create an MLTraining model with:
#   model_name: str, stripped and minimum length 3
#   version: int, greater than 0, default 1
#   learning_rate: float, greater than 0 and at most 1,
#                  and infinity/NaN must not be accepted
#   batch_size: int, positive and a multiple of 8
#   budget: Decimal, positive, max_digits=8, decimal_places=2
# Test one valid input and at least four invalid inputs.
# TODO: Write your code below.

from pydantic import BaseModel,ValidationError,Field,StringConstraints,PositiveInt 
from decimal import Decimal
from typing import Annotated

model_check = Annotated[str , StringConstraints(strip_whitespace=True,min_length=3)]

class mltraining(BaseModel):
    model_name : model_check 
    version : int = Field(default=1,gt=0)
    learning_rate : float = Field(gt=0 , lt=1,allow_inf_nan=False)
    batch_size : PositiveInt = Field(multiple_of=8)
    budget : Decimal = Field(gt=0 , max_digits=8,decimal_places=2)

m1 = mltraining(model_name=" ragg ",learning_rate=0.23,batch_size=16,budget=213.23)
print(m1)

# invalid 
try:
    mltraining(model_name="   sk",learning_rate=-123,batch_size=90,budget=-23.1212)
except ValidationError  as e:
    print(f"number of error count : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']} , type : {i['type']} , masg : {i['msg']}")



print("~"*20)

# Q22. Dynamic Default Based on Earlier Fields
# Create a ModelMetadata model with:
#   model_name: str
#   version: int = 1
#   full_name: str generated using default_factory and the validated
#              earlier fields, in the format "model_name:version"
# Create objects with default and custom versions.
# TODO: Write your code below.

from pydantic import BaseModel,Field

class modelmetadata(BaseModel):
    model_name : str
    version : int = 1
    full_name :str = Field(default_factory=lambda data : f"{data["model_name"]}:{data["version"]}")


mm1 = modelmetadata(model_name="rag")
print(mm1)
print(mm1.full_name)

print(":-:"*15)



# Q23. Fresh UUID and Timestamp for Every Object
# Create a Job model with:
#   job_id: UUID generated using Field(default_factory=uuid4)
#   created_at: datetime generated using a lambda with datetime.now(UTC)
#   job_name: str
# Create two objects and verify that their UUIDs and timestamps differ.
# TODO: Write your code below.
from pydantic import BaseModel,Field
from uuid import UUID,uuid4
from datetime import datetime,UTC


class job(BaseModel):
    job_id : UUID = Field(default_factory=uuid4)
    # created_at : datetime = datetime.now(UTC)
    created_at : datetime = Field(default_factory= lambda : datetime.now(UTC))
    job_name : str

j1 = job(job_name="ai_Engg")

j2=job(job_name="ml_engg")

print(j1)

print(j2)

print("[-]"*20)


# Q24. Nested List Validation and Hidden Internal Data
# Create an Experiment model with:
#   experiment_id: PositiveInt
#   scores: list of floats, each between 0 and 1
#   internal_vectors: list of floats, hidden from repr using repr=False
#   private_notes: str, excluded from model_dump using exclude=True
# Require scores to contain 2 to 8 values.
# Test valid and invalid data. Print the object and model_dump().
# TODO: Write your code below.

from pydantic import BaseModel,ValidationError,PositiveInt
from typing import Annotated

val = Annotated[float , Field(gt=0,le=1)]
class exp(BaseModel):
    experiment : PositiveInt
    scores : list[val] = Field(min_length=2,max_length=8)
    internal_vectors : list[float] = Field(repr=False)
    privet_notes : str = Field(exclude=True)

exp1 = exp(experiment=101,scores=[0.21,0.34,0.34],internal_vectors=[1,2,3,4,4],privet_notes="file aded")
print(exp1)
print(exp1.privet_notes)
print(exp1.model_dump())
print("--"*15)

try:
    exp(experiment=-123,scores=[324],internal_vectors=["23esd"],privet_notes="asdserdd")
    
except ValidationError as e:
    print(f"number of error in that case : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']},type : {i['type']} , masg : {i['msg']}")

print("<>"*20)




# Q25. Full Validation Challenge
# Create an EmployeeRecord model with:
#   employee_id: positive integer
#   name: stripped, title/uppercase text, 2 to 40 characters
#   email: string with a reasonable email-like pattern
#   experience: float, from 0 to 40 inclusive
#   salary: Decimal, greater than 0, max_digits=9, decimal_places=2
#   department: str with default "GENERAL"
#   api_secret: str excluded from serialization
#   record_id: UUID generated with default_factory
# Test:
#   a) valid employee data
#   b) invalid employee data
#   c) model_dump() output
#   d) whether two records receive different UUIDs
# TODO: Write your code below.

from pydantic import PositiveInt,BaseModel,StringConstraints,Field,ValidationError
from uuid import UUID,uuid4
from decimal import Decimal
from typing import Annotated

nam = Annotated[str,StringConstraints(strip_whitespace=True,to_upper=True,min_length=2 ,max_length=40)]
mail = Annotated[str , StringConstraints(pattern="^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")]

class employee(BaseModel):
    employee_id : PositiveInt
    name : nam
    email : mail
    experience : float = Field(ge=0 ,le=40)
    salary : Decimal = Field(gt=0,max_digits=9,decimal_places=2)
    department : str = Field(default="GENERAL")
    api_secrect : str = Field(exclude=True)
    record_id : UUID = Field(default_factory=uuid4)
#valid
cla = employee(employee_id=101,name="  ram ",email="ram12@gmail.com",experience=4,salary=135000.00,api_secrect="efsfd")
print(cla)
#invalid
try:
    employee(employee_id=-23,name="a",email="32",salary=-123.2,api_secrect="a23dc")
except ValidationError  as e:
    print(f"number of error found in that case : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']},type :{i['type']}, masg : {i['msg']}")

#model_dump output
print(cla.model_dump())

#check two have different uid
print(cla.record_id)
cla2 = employee(employee_id=103,name="  ramsad ",email="ramsad12@gmail.com",experience=4.5,salary=15000.00,api_secrect="efsfd")
print(cla2.record_id)
#both uuid has different


print(":<|>:"*15)
# ============================================================
# COMPANY / REAL-WORLD SCENARIOS — QUESTIONS 26 TO 30
# These are the final five questions. Treat them like small tasks
# assigned by a software development team.
# ============================================================

# Q26. Company HR — Employee Onboarding API
# Scenario:
# Your company is building an employee onboarding API. The API receives
# employee details from a web form.
#
# Create an EmployeeOnboarding model with:
#   employee_id: PositiveInt
#   full_name: stripped string, 3 to 50 characters
#   email: string validated with a suitable email-like pattern
#   age: int, 18 to 60 inclusive
#   department: one of the strings "IT", "HR", "FINANCE", "SALES"
#   joining_salary: Decimal, greater than 0, max_digits=9, decimal_places=2
#   temporary_password: excluded from serialization
#   created_at: current UTC datetime generated separately for each object
#
# Requirements:
#   1. Test a valid employee.
#   2. Test invalid age, salary, and email.
#   3. Print validation errors clearly.
#   4. Show model_dump() and confirm the temporary password is absent.
# TODO: Write your code below.

from pydantic import BaseModel,ValidationError,Field,StringConstraints,PositiveInt
from typing import Annotated,Literal
from datetime import datetime,UTC
from decimal import Decimal

val_name = Annotated[str , StringConstraints(strip_whitespace=True,min_length=3,max_length=50)]
val_email = Annotated[str, StringConstraints(pattern="^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")]

class employeeonbording(BaseModel):
    employee_id : PositiveInt
    full_name : val_name
    email : val_email
    age : int = Field(ge=18 , le=60)
    department : Literal["IT","HR","FINANCE","SALE"]
    joining_salary : Decimal = Field(gt=0,max_digits=9,decimal_places=2)
    temprory_password : str = Field(exclude=True)
    created_at : datetime = Field(default_factory=lambda : datetime.now(UTC))

#valid employee detail
e1 = employeeonbording(employee_id=101,full_name=" ram karan singh ",email="ram123@gmail.com",age=23,department="HR",joining_salary=3234.22,temprory_password="1243ram")
print(e1)
e2= employeeonbording(employee_id=101,full_name=" lalit patil ",email="lalit123@gmail.com",age=23,department="IT",joining_salary=135004.22,temprory_password="lalit233")
print(e2)
#invalid age,salary,email
#print(validation error) clearly
try:
    employeeonbording(employee_id=102,full_name="  sham bahu ",email="234",age=13,joining_salary="as21.23",temprory_password="asdasham")
except ValidationError as e:
    print(f"number of error found : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']}, masg : {i["msg"]}")

#use model_dump and confirm temprory_password is absent on that
print(e1.model_dump())

print(" / ? /"*10)

# Q27. E-commerce Company — Product Inventory API
# Scenario:
# An online shopping company needs to validate products before saving them.
#
# Create an InventoryProduct model with:
#   product_id: PositiveInt
#   product_name: stripped string, 3 to 60 characters
#   price: Decimal, greater than 0, max_digits=10, decimal_places=2
#   discount_percent: float from 0 to 80 inclusive
#   stock_quantity: int, greater than or equal to 0
#   tags: list[str], default_factory=list, maximum 8 tags
#   supplier_api_key: excluded from serialized output
#
# Requirements:
#   1. Create two products without tags and prove their lists are independent.
#   2. Test a product with invalid price, discount, and stock.
#   3. Print the product and its model_dump().
# TODO: Write your code below.

from pydantic import BaseModel,PositiveInt,ValidationError,Field,StringConstraints
from typing import Annotated
from decimal import Decimal

val_product_name = Annotated[str , StringConstraints(strip_whitespace=True,min_length=3,max_length=60)]

class Inventory(BaseModel):
    product_id : PositiveInt
    product_name : val_product_name
    price : Decimal = Field(gt=0 ,max_digits=10,decimal_places=2)
    discount_price : float = Field(ge=0 ,le=80)
    stock_quantity : int = Field(ge=0)
    tags : list[str] = Field(default_factory=list,max_length=8)
    suppiler_api_key : str = Field(exclude=True)


# Requirements:
#   1. Create two products without tags and prove their lists are independent.
i1 = Inventory(product_id=101,product_name=" kinderJOy ",price=45.89,discount_price=10.2,stock_quantity=8,suppiler_api_key="asd1223")
print(i1)
i2 = Inventory(product_id=102,product_name="  Happy-Happy ",price=10.00,discount_price=0,stock_quantity=10,suppiler_api_key="234fsd")
print(i2)
print("-"*10)
#   2. Test a product with invalid price, discount, and stock.
try:
    Inventory(product_id=103,product_name="  britania ",price="213dc",discount_price=90.999,stock_quantity=-76,suppiler_api_key="asdsa23")
except ValidationError as e:
    print(f"number of error found in that case : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']},type : { i['type']}, masg : {i['msg']}")

#   3. Print the product and its model_dump().
print(i1.model_dump())
print("|<>|"*15)
# Q28. FinTech Company — Payment Request Validation
# Scenario:
# A payment service must validate payment requests before processing them.
#
# Create a PaymentRequest model with:
#   transaction_id: UUID generated using default_factory=uuid4
#   customer_id: PositiveInt
#   amount: Decimal, greater than 0, max_digits=10, decimal_places=2
#   currency: exactly 3 uppercase letters
#   payment_method: "CARD", "UPI", or "NETBANKING"
#   idempotency_key: stripped string, length 10 to 50
#   card_secret: excluded from serialization
#   created_at: current UTC datetime generated per object
#
# Requirements:
#   1. Test valid CARD and UPI requests.
#   2. Test invalid amount, currency, and payment method.
#   3. Catch ValidationError and print all error details.
#   4. Verify card_secret does not appear in model_dump().
# TODO: Write your code below.

from pydantic import BaseModel,PositiveInt,Field,ValidationError,StringConstraints
from uuid import UUID,uuid4
from decimal import Decimal
from datetime import datetime,UTC
from typing import Annotated,Literal

val_currency = Annotated[str , StringConstraints(to_upper=True,max_length=3)]
val_idempotency_key = Annotated[str , StringConstraints(strip_whitespace=True,min_length=10,max_length=50)]

class paymentreq(BaseModel):
    transaction_id : UUID = Field(default_factory=uuid4)
    customer_id : PositiveInt
    amount : Decimal = Field(gt=0,max_digits=10,decimal_places=2)
    currency : val_currency
    payment_method : Literal["CARD","UPI","NETBANKING"]
    idempotency_key : val_idempotency_key
    card_secret : str = Field(exclude=True)
    created_at : datetime = Field(default_factory=lambda : datetime.now(UTC))


# Requirements:
#   1. Test valid CARD and UPI requests.
p1 = paymentreq(customer_id=1,amount=12.23,currency="Inr",payment_method="CARD",idempotency_key="  adss2347sd",card_secret="234sfd8")
print(p1)


#   2. Test invalid amount, currency, and payment method.
#   3. Catch ValidationError and print all error details.
try:
    p2 = paymentreq(customer_id=2,amount=-234,currency="123",payment_method="NET",idempotency_key="asasdq3h",card_secret="234ydb")
except ValidationError as e:
    print(f" number of error found : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']}, masg : {i['msg']}")


#   4. Verify card_secret does not appear in model_dump().
print(p1.model_dump())

print("???"*15)
# Q29. AI/ML Company — Model Training Job API
# Scenario:
# An ML platform accepts training jobs from data scientists.
#
# Create a TrainingJob model with:
#   job_id: UUID generated using default_factory
#   experiment_name: stripped string, 3 to 50 characters
#   parent_run_id: str | None (required key; None is allowed)
#   learning_rate: float, greater than 0 and at most 1,
#                  allow_inf_nan=False, default 0.001
#   batch_size: positive integer and multiple of 8
#   epochs: int, from 1 to 500
#   budget: Decimal, greater than 0, max_digits=9, decimal_places=2
#   metrics: dict[str, float] using default_factory=dict
#   access_token: excluded from serialization
#   created_at: current UTC datetime generated per object
#
# Requirements:
#   1. Create two jobs and verify different job IDs.
#   2. Test parent_run_id=None and a string run ID.
#   3. Test invalid learning rate, batch size, epochs, and budget.

#   4. Print model_dump() and confirm access_token is absent.
# TODO: Write your code below.

from pydantic import BaseModel,PositiveInt,Field,ValidationError,StringConstraints
from uuid import UUID,uuid4
from typing import Annotated
from datetime import datetime,UTC

val_exp_name = Annotated[str , StringConstraints(strip_whitespace=True,min_length=3,max_length=50)]


class traningjob(BaseModel):
    job_id : UUID = Field(default_factory=uuid4)
    experiment_name : val_exp_name
    parent_run_id : str | None = None
    lerning_rate : float = Field(default=0.001,ge=0,le=1,allow_inf_nan=True)
    batch_size : PositiveInt = Field(multiple_of=8)
    epochs : int = Field(ge=1,le=500)
    budget : Decimal = Field(gt = 0 ,max_digits=9,decimal_places=2)
    matric : dict[str,float] = Field(default_factory=dict)
    access_token : int = Field(exclude=True)
    created_at : datetime = Field(default_factory=lambda : datetime.now(UTC))

#   1. Create two jobs and verify different job IDs.
#   2. Test parent_run_id=None and a string run ID.

t1 = traningjob(experiment_name=" papertest  ",lerning_rate=0.12,batch_size=16,epochs=15,budget=12.23,matric={"ass":12.3,"ad":33.4},access_token=123328)
print(t1)
t2 = traningjob(experiment_name="test  ",lerning_rate=0.2,batch_size=32,epochs=90,budget=120.23,matric={"ass":234.3,"ad":323423.4},access_token=123328)
print(t2)
#   3. Test invalid learning rate, batch size, epochs, and budget.
try:
    traningjob(experiment_name="test  ",lerning_rate=23421.12342,batch_size=6,epochs=9000,budget=12000.23,matric={"ass":234.3,"ad":323423.4},access_token=123328)
except ValidationError as e:
    print(f"number of error : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']},masg :{i['msg']}")


#   4. Print model_dump() and confirm access_token is absent.
print(t1.model_dump())

print("-*-"*15)

# Q30. SaaS Company — User Registration and API Profile
# Scenario:
# Your company is developing a SaaS application. A registration endpoint
# receives user details and creates a public API response.
#
# Create two models:
#
# A. UserRegistration:
#   user_id: PositiveInt
#   username: stripped, uppercase string, 3 to 20 characters
#   email: string validated with a suitable email-like pattern
#   age: int, at least 18
#   password: str, minimum 10 characters, excluded from serialization
#   phone_number: str | None = None
#   account_type: "FREE", "PRO", or "ENTERPRISE"
#   created_at: current UTC datetime generated per object
#   is_active: bool = True
#
# B. PublicUserResponse:
#   user_id: int
#   username: str
#   email: str
#   account_type: str
#   is_active: bool
#   created_at: datetime
#
# Requirements:
#   1. Validate a correct registration request.
#   2. Test missing required fields and invalid values.
#   3. Test phone_number both when omitted and when None is supplied.
#   4. Ensure password is not included in serialized registration output.
#   5. Build a PublicUserResponse using only safe public data from the
#      validated registration object.
#   6. Print the public response as a dictionary and JSON.
#   7. Explain in comments why an API should return a dedicated public
#      response model instead of exposing internal fields.
# TODO: Write your code below.

from pydantic import BaseModel,ValidationError,Field,StringConstraints,PositiveInt
from typing import Annotated,Literal
from datetime import datetime,UTC

val_username = Annotated[str , StringConstraints(strip_whitespace=True,to_upper=True,min_length=3,max_length=20)]

val_emaill = Annotated[str ,StringConstraints(pattern="^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")]

class userregistration(BaseModel):
    user_id : PositiveInt
    username : val_username
    email : val_emaill
    age : int = Field(gt=18)
    password : str = Field(min_length=10,exclude=True)
    phone_number : str |None = None
    account_type : Literal["FREE","PRO","ENTIREPRICE"]
    created_at : datetime = Field(default_factory=lambda : datetime.now(UTC))
    is_active : bool = True



class publicuserresponce(BaseModel):
    user_id : int
    user_name : str
    email : str
    account_type : str
    is_active : bool
    created_at : datetime


u1 = userregistration(user_id=101,username="  sham ",email="sham12@GMAIL.com",age=45,password="234f1233eaedsn",account_type="FREE")

print(u1)
print(' >><< '*10)

p1 = publicuserresponce(user_id=u1.user_id,user_name=u1.username,email=u1.email,account_type=u1.account_type,is_active=u1.is_active,created_at=u1.created_at)

print(p1)

print(p1.model_dump())
