

from datetime import datetime
from enum import StrEnum
from pathlib import Path
from typing import Literal
from uuid import UUID

from pydantic import (
    AwareDatetime,
    BaseModel,
    ByteSize,
    EmailStr,
    FilePath,
    FutureDate,
    HttpUrl,
    Json,
    PastDate,
    SecretStr,
    ValidationError,
)


# ============================================================
# LEVEL 1 - SIMPLE (Q1 to Q5)
# ============================================================

# Q1. Literal - User Role
# Create a model UserAccount with:
#   username: str
#   role: Literal["admin", "customer", "staff"]
# Test all three valid roles.
# Then test an invalid role such as "manager".
# TODO: Write your code below.

from pydantic import BaseModel,ValidationError
from typing import Literal

class lit(BaseModel):
    username : str
    role : Literal["admin","customer","staff"]

#valid senario
l1 = lit(username="ram",role="admin")
print(l1)

#invalid senario
try:
    lit(username=" shan",role="12vscode")
except ValidationError as e:
    print(f"number of error : {e.error_count()}")
    for i in e.errors():
        print(f"field :{i['loc']},masg :{i['msg']}")

# Q2. StrEnum - Order Status
# Create a StrEnum named OrderStatus with:
#   PLACED = "placed"
#   SHIPPED = "shipped"
#   DELIVERED = "delivered"
#   CANCELLED = "cancelled"
# Create an Order model with order_id: int and status: OrderStatus.
# Test using both OrderStatus.PLACED and the string "shipped".
# Also test an invalid status.
# TODO: Write your code below.

#strEnum use with class and it is for string only

from pydantic import BaseModel,ValidationError
from enum import StrEnum

class orderstatus(StrEnum):
    PLACED = "placed"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"

class order_id(BaseModel):
    order_id : int
    status : orderstatus
#valid senario
o1 = order_id(order_id=101,status=orderstatus.PLACED)
print(o1)
o2  = order_id(order_id=102,status="shipped")
print(o2)

#invalid senario
try:
    order_id(order_id=123,status="ab")
except ValidationError as e:
    print(f"number of error found : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']}, masg : {i['msg']}")



print("> <"*20)


# Q3. UUID - Unique Employee ID
# Create an Employee model with:
#   employee_id: UUID
#   name: str
# Pass a valid UUID as a string.
# Test an invalid UUID string.
# Explain in a comment why UUID is useful for unique identifiers.
# TODO: Write your code below.

from pydantic import BaseModel,ValidationError
from uuid import UUID

class emp(BaseModel):
    emp_id : UUID
    name : str

#valid
e = emp(emp_id="d15782d9-3d8f-4624-a88b-c8e836569df8",name="ram")
print(e)

#invalid senario
try:
    emp(name=2311)
except ValidationError as e:
    print(f"number of error :{e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']},masg : {i['msg']}")

print(": - :"*10)

# Q4. PastDate - Date of Birth
# Create a Student model with:
#   name: str
#   date_of_birth: PastDate
# Test a date in the past and a date in the future.
# TODO: Write your code below.

from pydantic import BaseModel,ValidationError,PastDate

class stu(BaseModel):
    name : str
    date_of_birth : PastDate

s1 = stu(name="ram",date_of_birth="2003-11-01")
print(s1)

#invalid senario
try:
    stu(name="sham",date_of_birth="2027-12-21")
except ValidationError as e:
    print(f"number of error :{e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']},masg : {i['msg']}")


print("~ | "*15)

# Q5. FutureDate - Event Booking
# Create an Event model with:
#   event_name: str
#   event_date: FutureDate
# Test one future date and one past date.
# TODO: Write your code below.

from pydantic import BaseModel,ValidationError,FutureDate

class event(BaseModel):
    event_name : str
    event_date : FutureDate

#valid
e1 = event(event_name="wedding",event_date="2028-12-21")
print(e1)
#invalid senario
try:
    event(event_name="holi_function",event_date="2024-10-20")
except ValidationError as e:
    print(f"number of error :{e.error_count()}")
    for i in e.errors():
        print(f"filed : {i['loc']},masg : {i["msg"]}")
 


# ============================================================
# LEVEL 2 - MEDIUM (Q6 to Q10)
# ============================================================

# Q6. AwareDatetime - Appointment Time
# Create an Appointment model with:
#   patient_name: str
#   appointment_time: AwareDatetime
# Test:
#   a) "2027-03-15T10:30:00+05:30" (timezone-aware)
#   b) "2027-03-15T10:30:00" (no timezone)
# Observe which input is accepted and explain why in a comment.
# TODO: Write your code below.
from pydantic import BaseModel,ValidationError,AwareDatetime

class app(BaseModel):
    patient_name : str
    appointment_time : AwareDatetime

#valid
a1 = app(patient_name="kamal",appointment_time="2027-03-15T10:30:00+05:30")
print(a1)
#invalid senario
try:
 app(patient_name="sam",appointment_time="2027-03-15T10:30:00")
except ValidationError as e:
    print(f"number of error :{e.error_count()}")
    for i in e.errors():
        print(f"filed : {i['loc']},masg : {i["msg"]}")
     
    

print("|  |"*10)

# Q7. SecretStr - Login Credentials
# Create a Login model with:
#   username: str
#   password: SecretStr
# Print the model and observe how the password is displayed.
# Then use get_secret_value() to access the original password.
# TODO: Write your code below.
from pydantic import BaseModel,ValidationError,SecretStr

class login(BaseModel):
    username : str
    password : SecretStr

p1 = login(username="ram",password="234jsdb237snb")
print(p1)
print(p1.password.get_secret_value())
print("? - >"*10)


# Q8. HttpUrl and EmailStr - User Profile
# Create a UserProfile model with:
#   name: str
#   email: EmailStr
#   website: HttpUrl
# Test one valid profile.
# Test invalid email and website values separately.
# TODO: Write your code below.

from pydantic import BaseModel,ValidationError,HttpUrl,EmailStr

class userprof(BaseModel):
    name : str
    email : EmailStr
    website : HttpUrl

#valid 
u1 = userprof(name="ram",email="ram234@gmail.com",website="http://www.google.com")

print(u1)

#invalid senario
try:
    userprof(name="kamala",email="kam123.com",website="www.yahoo.com")
except ValidationError as e:
    print(f"number of error :{e.error_count()}")
    for i in e.errors():
        print(f"filed : {i['loc']},masg : {i["msg"]}")

print(" >><< "*10)
# Q9. FilePath - Existing File Validation
# Create a Document model with:
#   file_path: FilePath
# Test it with the path of an existing file on your computer.
# Test it with a path that does not exist.
# Tip: You can create a small test file first, or use this Python file's path:
#      __file__
# TODO: Write your code below.

from pydantic import BaseModel,ValidationError,FilePath

class doc(BaseModel):
    file : FilePath

#valid
f1 = doc(file=r"S:\vs_code\github_repository\FastApi\Practice_question\pydantic_practice_01.py")
print(f1)
#invalid
try:
 doc(file=r"S:\vs_code\github_repository\FastApi\12")
except ValidationError as e:
    print(f"number of error :{e.error_count()}")
    for i in e.errors():
        print(f"filed : {i['loc']},masg : {i["msg"]}")

print("! - !"*10)

# Q10. ByteSize - Upload Size
# Create an Upload model with:
#   filename: str
#   size: ByteSize
# Pass values such as "500KB", "6MB", and "2GB".
# Print the parsed size and its human_readable() value.
# Also print the size in bytes.
# TODO: Write your code below.

from pydantic import BaseModel,ByteSize

class up(BaseModel):
    filename : str
    size : ByteSize

#valid 
up1 = up(filename="test-01",size="500KB")
print(up1)
print(up1.size.human_readable())
print(up1.size)

print("|_|"*20)


# ============================================================
# LEVEL 3 - HARD (Q11 to Q12)
# ============================================================

# Q11. Json - Validate JSON Configuration
# Create an AppConfig model with:
#   settings: Json[dict[str, int]]
# Pass a JSON string like:
#   '{"retries": 3, "timeout": 30, "workers": 4}'
# Test:
#   a) Invalid JSON text.
#   b) Valid JSON text containing a value that is not an integer.
# Remember: Json expects JSON input (usually a JSON string), then validates
# the parsed Python value against the declared type.
# TODO: Write your code below.

from pydantic import BaseModel,Json,ValidationError

class appconfig(BaseModel):
    setting : Json[dict[str,int]]

k='{"retries": 3, "timeout": 30, "workers": 4}'
k1 = appconfig(setting= k)
print(k)
#invalid senario
try:
    appconfig(setting='{"retries":3,"time":10.20}')
except ValidationError as e:
    print(f"number of error : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']},masg : {i['msg']}")




# Q12. Combine Multiple Special Types
# Create a CourseRegistration model with:
#   registration_id: UUID
#   student_name: str
#   email: EmailStr
#   course_mode: Literal["online", "offline"]
#   payment_status: StrEnum with values "paid", "pending", "failed"
#   registered_on: PastDate
#   course_url: HttpUrl
# Test one completely valid registration.
# Then test at least three invalid fields (one at a time).
# TODO: Write your code below.


# ============================================================
# LEVEL 4 - REAL-LIFE COMPANY SCENARIOS (Q13 to Q15)
# ============================================================

# Q13. E-commerce Company - Order and Payment Validation
# An e-commerce company receives order details from its website.
#
# Create:
#   PaymentStatus (StrEnum): "pending", "paid", "failed", "refunded"
#   CustomerOrder model:
#       order_id: UUID
#       customer_name: str
#       customer_email: EmailStr
#       status: PaymentStatus
#       amount: float
#       invoice_url: HttpUrl
#       order_date: PastDate
#
# Requirements:
#   1. Accept valid order details.
#   2. Reject an invalid email, payment status, and URL.
#   3. Reject an order date in the future.
#   4. Print validation error count and each error's field and message.
# TODO: Write your code below.


# Q14. Cloud Storage Company - File Upload API
# A cloud storage company allows customers to upload documents.
#
# Create a FileUploadRequest model with:
#   upload_id: UUID
#   user_email: EmailStr
#   filename: str
#   file_size: ByteSize
#   file_location: FilePath
#   visibility: Literal["private", "team", "public"]
#
# Requirements:
#   1. Test file sizes such as "750KB", "3MB", and "1GB".
#   2. Show file size in bytes and human-readable format.
#   3. Test an invalid visibility value.
#   4. Test a file path that does not exist.
#   5. Handle validation errors without stopping the whole program.
# TODO: Write your code below.


# Q15. Meeting Platform Company - Schedule a Video Meeting
# A company is building an API to schedule online meetings.
#
# Create a MeetingRequest model with:
#   meeting_id: UUID
#   organizer_email: EmailStr
#   meeting_title: str
#   meeting_time: AwareDatetime
#   meeting_link: HttpUrl
#   meeting_password: SecretStr
#   settings: Json[dict[str, int]]
#
# Requirements:
#   1. Accept a timezone-aware meeting time, for example:
#      "2027-05-20T14:00:00+05:30"
#   2. Reject a meeting time without timezone information.
#   3. Validate the organizer's email and meeting URL.
#   4. Keep the meeting password hidden when printing the model.
#   5. Validate settings JSON such as:
#      '{"waiting_room": 1, "max_participants": 50}'
#   6. Test at least three invalid scenarios and print readable errors.
# TODO: Write your code below.


# ============================================================
# END OF WORKSHEET
# ============================================================
