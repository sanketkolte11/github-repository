# ### Q1. Raw Student Record Cleaner *(Easy — 6 Points)*
# You are given messy raw student records from a training batch:

# ```python
# raw_records = [
#     {"name": "  ram patil  ", "score": 82},
#     {"name": "SHYAM JOSHI ", "score": 45},
#     {"name": "  geeta rao", "score": 91},
#     {"name": "arjun ", "score": 59},
# ]
# ```

# **Tasks:**
# 1. Using a **list comprehension** (or dictionary comprehension inside a list comprehension), build `passed_students` containing only students with `score >= 60`, where each `"name"` is stripped of extra whitespace and converted to Title Case (`"Ram Patil"`).
# 2. Write a function `average_score(records: list[dict]) -> float` that returns the average score of a list of records, and safely handles an **empty list `[]`** using `try / except ZeroDivisionError` (returning `0.0`).
# 3. Print `passed_students`, `average_score(passed_students)`, and `average_score([])`.

raw_records = [
    {"name": "  ram patil  ", "score": 82},
    {"name": "SHYAM JOSHI ", "score": 45},
    {"name": "  geeta rao", "score": 91},
    {"name": "arjun ", "score": 59},
]

rec = [{"name" : rec["name"].strip().title(), "score" : rec["score"]}for rec in raw_records if rec["score"]>=60]
print(rec)

print("> >"*10)

def average_score(records:list[dict]) -> float:
    summ=0
    for i in records:
        summ += i["score"]
    avg = summ / len(records)
    return avg

try:
    print(average_score(raw_records))
    print(average_score([]))
except ZeroDivisionError as e:
    print(e)

print("->"*10)


# ### Q2. OOP Bank Account with Guardrails *(Easy — 7 Points)*
# Build a plain Python class `BankAccount` (no Pydantic yet):

# **Requirements:**
# 1. `__init__(self, owner: str, balance: float = 0.0)` stores `owner` and `balance`. Raise `ValueError` if the initial `balance < 0`.
# 2. `deposit(self, amount: float) -> float`: adds `amount` to `balance` and returns the new balance. Raise `ValueError` if `amount <= 0`.
# 3. `withdraw(self, amount: float) -> float`: subtracts `amount` from `balance` and returns the new balance. Raise `ValueError` if `amount <= 0` **or** if `amount > self.balance` (`"Insufficient funds"`).
# 4. `__str__(self) -> str`: returns a clean readable summary like `"BankAccount(owner='Ram', balance=1500.00)"`.

# **Verification Checks:**
# - Create an account for `"Ram"` with `1000.0`, deposit `500.0`, withdraw `300.0`, and print the account.
# - Prove via `try / except ValueError` that withdrawing `5000.0` and depositing `-100.0` both raise `ValueError`.
class InsufficientBalanceError(Exception):
    pass

class BankAccount():
    def __init__(self,owner : str,balance : float = 0.0):
        self.owner = owner
        if balance < 0:
            raise ValueError("Initial balance is zero")
        self.balance = balance

    def __str__(self)->str:
        return f"BankAccount(owner = {self.owner},balance = {self.balance})"

    def deposite(self, amount : float) -> float:
        if amount <= 0:
            raise ValueError("amount must be gt 0")
        else:
            self.balance += amount
            return self.balance

    def withdrawl(self,amount : float) -> float:
        if amount <= 0:
            raise ValueError("amount must be gt 0")
        elif amount > self.balance:
            raise InsufficientBalanceError("amount must be less than balance ")
        else:
            self.balance -= amount
            return self.balance

#verification check:
try:
    v1=BankAccount("Ram",1000)
    print(v1.deposite(500.0))
    print(v1.withdrawl(300.0))
    print(v1.__str__())

    # print(v1.deposite(-100.0))
    # print(v1.withdrawl(5000.0))

except ValueError as e:
    print(e)
except InsufficientBalanceError as e:
    print(e)

print(">-<"*10)

### Q3. OOP Inheritance & Polymorphism (`BaseProcessor`) *(Medium — 7 Points)*
# You are building a lightweight text preprocessing pipeline in pure Python OOP:

# **Requirements:**
# 1. Create a parent class `BaseProcessor`:
#    - `__init__(self, name: str)` stores `self.name`.
#    - `process(self, text: str)` raises `NotImplementedError("Subclasses must implement process()")`.
# 2. Create child class `TextCleaner(BaseProcessor)` that overrides `process(self, text: str) -> str` to strip leading/trailing spaces and convert the text to lowercase.
# 3. Create child class `WordCounter(BaseProcessor)` that overrides `process(self, text: str) -> int` to return the number of words in the cleaned text.
# 4. Put instances of both subclasses into a `processors` list, loop over them on `"   Hello AI Engineers   "`, and print `f"{p.name} -> {p.process(sample)}"`.

class Baseprocessor():
    def __init__(self,name:str):
        self.name = name

    def process(self,text: str):
        raise NotImplementedError("subclasses must implement process()")

class Textcleaner(Baseprocessor):
    def process(self, text : str)->str:
        return text.strip().lower()

class Wordcounter(Baseprocessor):
    def process(self, text: str)-> int:
        return len(text.split())

try:
    listt=[Textcleaner(" hello "),Wordcounter("len check")]
    textt ="hello ai engg"

    for i in listt:
        print(f"{i.name} --> {i.process(textt)}")

except NotImplementedError as e:
    print(e)


        

print("| - |"*10)

# '''Q4. Type-Annotated Functions, Literal, & StrEnum (Easy — 8 Points)
# Write clean Python type hints (no Pydantic yet) for the following:
# Requirements:'''
'''
5. **Runtime Proof:** Demonstrate in 2 lines why plain Python type hints are passive (e.g., passing `"not_a_number"` or `"critical"` still executes without raising a runtime `TypeError`).'''

# # 1.Define a StrEnum named LogLevel with INFO = "info", WARNING = "warning", ERROR = "error".
from typing import Literal
from enum import StrEnum


class loglevel(StrEnum):
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"



# # 2.Write a function format_metric(name: ..., value: ..., unit: ... = None) -> str:
# # name is a str
# # value can be an int or float
# # unit is optional (str | None = None)
# # Returns "accuracy = 0.94" (when unit is None) or "latency = 120 ms" (when unit="ms").


def fromat_metrics(name:str,value:int | float,unit:str | None = None) -> str:
        if unit == None:
            return f"{name} = {value}"
        elif unit =="ms":
            return f"{name} ={value} {unit} "


print(fromat_metrics("accuracy",0.94))
print(fromat_metrics("latency",120,"ms"))

# # 3.Write a function log_alert(message: str, priority: Literal["low", "medium", "high"], level: LogLevel = LogLevel.INFO) -> str that returns a formatted alert string.

def log_alert(message:str,priority : Literal["low","medium","high"],level : loglevel = loglevel.INFO) -> str:
    return f"{priority} -> {level} -> {message}"

print(log_alert(message="new file added",priority="low",level=loglevel.WARNING))
print(log_alert(message="new data is merged",priority="medium",level=loglevel.INFO))



# # 4.Write a function count_labels(labels: list[str]) -> dict[str, int] that returns a frequency dictionary of each label.

def count_labels(labels : list[str]) -> dict[str,int]:
    empty_dict = {}

    for i in labels:
        if i in empty_dict:
            empty_dict[i] = empty_dict[i]+1
        else:
            empty_dict[i]=1

    return empty_dict


a = count_labels(["alex","peter","rosy","peter","jack","alex","peter"])
print(a)

print(" - "*10)

# ### Q5. `Product` Model, Lax Coercion, & Multi-Error Inspection *(Easy — 8 Points — Step 1)*
# Create a Pydantic `BaseModel` named `Product` with fields:
# - `product_id: int`
# - `name: str`
# - `price: float`
# - `in_stock: bool`

# **Tasks:**
# 1. **Valid Coerced Path:** Validate `{"product_id": "50", "name": "Mechanical Keyboard", "price": "199.99", "in_stock": "yes"}`, print the model, and print `type(...)` for all 4 attributes to prove coercion happened.
# 2. **Broken Input Path (All-at-Once Errors):** Inside `try / except ValidationError as e:`, test an invalid payload with **at least 3 simultaneous errors** (for example: `product_id=12.7` [lossy float], `name=101` [int passed to str in v2], and missing `price`). Print `e.error_count()` and loop over `e.errors()` printing `err["loc"]`, `err["type"]`, and `err["msg"]`.

from pydantic import BaseModel,ValidationError

class product(BaseModel):
    product_id : int
    name : str
    price : float
    in_stock : bool

# try:

Validate = {
    "product_id": "50", 
    "name": "Mechanical Keyboard",
    "price" : "199.99", 
    "in_stock": "yes"
    }

check1 = product.model_validate(Validate)
print(check1)
print(type(check1.product_id))
print(type(check1.name))
print(type(check1.price))
print(type(check1.in_stock))


try:
    data={
        "product_id":"5032ead",
        "price":"199.00"
    }
    product.model_validate(data)
except ValidationError as e:
    print(f"number of error : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']},type : {i['type']}, masg : {i['msg']}")

print("| |"*20)
# ### Q6. Required vs. Nullable vs. Optional, `default_factory`, & `model_fields_set` *(Medium — 9 Points — Step 2)*
# Create an ML experiment tracking model `ExperimentLog(BaseModel)` with **exact** field rules:
# - `run_id`: auto-generated fresh `UUID` for every instance (`Field(default_factory=...)`)
# - `created_at`: auto-generated fresh UTC `datetime` for every instance (`Field(default_factory=...)`)
# - `experiment_name`: **required, non-nullable** `str`
# - `parent_run_id`: **required key, nullable** (`str | None`)
# - `learning_rate`: **optional, non-nullable** `float` defaulting to `0.001`
# - `notes`: **optional, nullable** `str | None = None`
# - `tags`: fresh empty `list[str]` by default (`Field(default_factory=list)`)

# **Tasks:**
# 1. Create two separate instances:
#    - `log1 = ExperimentLog(experiment_name="baseline_v1", parent_run_id=None)`
#    - `log2 = ExperimentLog(experiment_name="tuned_v2", parent_run_id="run-001", notes="Best run")`
# 2. Assert/prove `log1.run_id != log2.run_id` and `log1.tags is not log2.tags`.
# 3. Print `log1.model_fields_set` and `log2.model_fields_set` — notice which fields appear and which defaults do not.
# 4. Test inside `try / except ValidationError`: omitting `parent_run_id` completely **fails**, and passing `learning_rate=None` **fails**.

from pydantic import  BaseModel,ValidationError,Field
from uuid import UUID,uuid4
from datetime import datetime,UTC

class Experimentlog(BaseModel):
    run_id : UUID = Field(default_factory=uuid4)
    created_at : datetime = Field(lambda : datetime.now(UTC))
    experiment_name : str
    parent_run_id : str | None 
    lerning_rate : float = 0.001
    notes : str | None = None
    tags : list[str] = Field(default_factory=list)

# **Tasks:**
# 1. Create two separate instances:
log1 = Experimentlog(experiment_name="baseline_v1", parent_run_id=None)
print(log1)

log2 = Experimentlog(experiment_name="tuned_v2", parent_run_id="run-001", notes="Best run")
print(log2)

print("<-"*10)
# 2. Assert/prove `log1.run_id != log2.run_id` and `log1.tags is not log2.tags`.
print(log1.run_id != log2.run_id)
print(log1.tags is not log2.tags )

print("~|~"*10)
# 3. Print `log1.model_fields_set` and `log2.model_fields_set` — notice which fields appear and which defaults do not.
print(log1.model_fields_set)
print(log2.model_fields_set)


# 4. Test inside `try / except ValidationError`: omitting `parent_run_id` completely **fails**, and passing `learning_rate=None` **fails**.

try:
    Experimentlog(experiment_name="test1",lerning_rate= None)

except ValidationError as e:
    print(f"number of error : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']},type : {i['type']}, masg : {i['msg']}")

print("<>"*10)

# ### Q7. Numeric Constraints, Boundaries, & Blocking `NaN`/`inf` *(Medium — 9 Points — Step 3)*
# Create `MLTrainingConfig(BaseModel)` with:
# - `epochs`: `int` strictly `>= 1` and `<= 500`
# - `batch_size`: `int` strictly `> 0`, `<= 256`, and a **multiple of `8`** (default `32`)
# - `learning_rate`: `float` strictly `> 0.0` and `< 1.0`, **blocking `NaN` and `inf`** (`allow_inf_nan=False`)
# - `dropout`: `float` `>= 0.0` and `<= 0.5`, **blocking `NaN` and `inf`** (default `0.1`)

# **Tasks:**
# 1. Verify boundary case `epochs=1, learning_rate=0.001, dropout=0.0` **passes**.
# 2. Inside separate `try / except ValidationError` blocks (or a loop over bad cases), verify all 4 invalid inputs **fail**:
#    - `epochs=0`
#    - `batch_size=15` (not a multiple of 8)
#    - `learning_rate=float("nan")`
#    - `dropout=float("inf")```

from pydantic import BaseModel,ValidationError,Field

class MLtrainingconfig(BaseModel):
    epochs : int = Field(ge=1,le=500)
    batch_size : int = Field(gt=0 ,le=256,multiple_of=8,default=32)
    learning_rate : float = Field(gt=0.0,lt=1.0,allow_inf_nan=False)
    dropout : float = Field(ge=0.0,le=0.5,default=0.1,allow_inf_nan=False)

m1=MLtrainingconfig(epochs=1, learning_rate=0.001, dropout=0.0)
print(m1)

try:
    MLtrainingconfig(epochs=0,batch_size=15,learning_rate=None,dropout="sdf23")
except ValidationError as e:
    print(f"number of error : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']},type : {i['type']}, masg : {i['msg']}")


print(":-:"*10)
# ### Q8. Reusable `Annotated` Types, `StringConstraints`, & List Element Bounds *(Industry-Ready — 10 Points — Step 3)*
# You are building a grading & embedding submission validator.

# **Tasks:**
# 1. Define 3 reusable `Annotated` custom types:
#    - `CleanName`: stripped non-empty string with `min_length=2` using `StringConstraints`.
#    - `CourseCode`: stripped, auto-uppercased string matching 2–4 letters, a hyphen, and 3 digits (e.g., `" ai-101 "` → `"AI-101"`). *(Remember the `StringConstraints` execution order when writing your `pattern`!)*
#    - `Probability`: `float` between `0.0` and `1.0` inclusive, with `allow_inf_nan=False`.
# 2. Create `EvalSubmission(BaseModel)` using those custom types:
#    - `student_name: CleanName`
#    - `course_code: CourseCode`
#    - `scores: list[Probability] = Field(min_length=1, max_length=5)`
#    - `embedding: list[float] = Field(min_length=3, max_length=3, repr=False)`
# 3. **Valid Check:** Create a submission with `student_name="  ram patil  "`, `course_code="  ml-204 "`, `scores=[0.85, 0.92]`, `embedding=[0.1, -0.4, 0.7]`. Print the object and verify `course_code == "ML-204"` and `embedding` is hidden from `print()`.
# 4. **Negative Checks:** Test via `try / except ValidationError` that:
#    - `student_name="   "` (whitespace-only) is **rejected**.
#    - `scores=[0.8, 1.25]` (element inside list `> 1.0`) is **rejected**, and print `err["loc"]` to show the exact failing list index.

from pydantic import BaseModel,ValidationError,Field,StringConstraints
from typing import Annotated

cleanname = Annotated[str,StringConstraints(strip_whitespace=True,min_length=2)]

coursecode = Annotated[str,StringConstraints(strip_whitespace=True,to_upper=True,pattern = r"^[aA-Za-z]{2,5}-\d{3}$")]

probability = Annotated[float, Field(gt=0.0,le=1.0,allow_inf_nan=False)]


class evalsubmission(BaseModel):
    student_name : cleanname
    course_code : coursecode
    scores :list[probability] = Field(min_length=1,max_length=5)
    embedding : list[float] = Field(min_length=3,max_length=3,repr=False)


# 3. **Valid Check:** Create a submission with `student_name="  ram patil  "`, `course_code="  ml-204 "`, `scores=[0.85, 0.92]`, `embedding=[0.1, -0.4, 0.7]`. Print the object and verify `course_code == "ML-204"` and `embedding` is hidden from `print()`.

e1=evalsubmission(student_name="  ram patil  ",course_code="  ml-204",scores=[0.85, 0.92],embedding=[0.1, -0.4, 0.7])
print(e1)

# 4. **Negative Checks:** Test via `try / except ValidationError` that:
#    - `student_name="   "` (whitespace-only) is **rejected**.
#    - `scores=[0.8, 1.25]` (element inside list `> 1.0`) is **rejected**, and print `err["loc"]` to show the exact failing list index.
try:
    evalsubmission(student_name="   ",scores=[0.8, 1.25])
except ValidationError as e:
    print(f"number of error : {e.error_count()}")
    for i in e.errors():
        print(f"field : {i['loc']},type : {i['type']}, masg : {i['msg']}")

print("[-]"*10)

# ### Q9. Controlled Vocabularies, Dates & Timezones *(Medium — 9 Points — Step 4)*
# Create `StudentEnrollment(BaseModel)` with:
# - `enrollment_id: UUID`
# - `student_name: str`
# - `dob: PastDate`
# - `department: Department` — a `StrEnum` with `CS = "Computer Science"`, `AI = "Artificial Intelligence"`, `DS = "Data Science"`
# - `study_mode: Literal["online", "offline", "hybrid"]`
# - `enrolled_at: AwareDatetime`

# **Tasks:**
# 1. Validate a valid record using raw JSON-style strings:
#    - `enrollment_id="d15782d9-3d8f-4624-a88b-c8e836569df8"`
#    - `dob="2001-08-15"`
#    - `department="Artificial Intelligence"`
#    - `study_mode="hybrid"`
#    - `enrolled_at="2026-12-05T10:30:00+05:30"`
# 2. Print `type(enrollment_id)`, `type(dob)`, and check `department == "Artificial Intelligence"`.
# 3. Inside `try / except ValidationError`, verify that **all 3** fail together: future `dob="2099-01-01"`, invalid `study_mode="weekend"`, and naive `enrolled_at="2026-12-05T10:30:00"` (missing timezone).

from pydantic import BaseModel,ValidationError,Field,PastDate,AwareDatetime
from datetime import datetime,UTC
from uuid import UUID
from enum import StrEnum
from typing import Literal

class Department(StrEnum):
    CS = "Computer Science"
    AI = "Artificial Intelligence"
    DS = "Data Science"

class studentenrollment(BaseModel):
    enrollment_id : UUID
    student_name : str
    dob : PastDate
    department : Department
    study_mode: Literal["online", "offline", "hybrid"]
    enrolled_at: AwareDatetime

# 1. Validate a valid record using raw JSON-style strings:
# #    - `enrollment_id="d15782d9-3d8f-4624-a88b-c8e836569df8"`
# #    - `dob="2001-08-15"`
# #    - `department="Artificial Intelligence"`
# #    - `study_mode="hybrid"`
# #    - `enrolled_at="2026-12-05T10:30:00+05:30"`

raw_json='{"enrollment_id":"d15782d9-3d8f-4624-a88b-c8e836569df8","student_name":"sham","dob":"2001-08-15","department":"Artificial Intelligence","study_mode":"hybrid","enrolled_at":"2026-12-05T10:30:00+05:30"}'

s1 = studentenrollment.model_validate_json(raw_json)

print(s1)

# 2. Print `type(enrollment_id)`, `type(dob)`, and check `department == "Artificial Intelligence"`.

print(type(s1.enrollment_id))

print(type(s1.dob))
print(s1.department =="Artificial Intelligence")

# 3. Inside `try / except ValidationError`, verify that **all 3** fail together: future `dob="2099-01-01"`, invalid `study_mode="weekend"`, and naive `enrolled_at="2026-12-05T10:30:00"` (missing timezone).

try:
    studentenrollment(enrollment_id="d15782d9-3d8f-4624-a88b-c8e836569df8",student_name="kamal",dob="2099-01-01",department="Artificial Intelligence",study_mode="weekend",enrolled_at="2026-12-05T10:30:00")
except ValidationError as e:
    print(f"number of error : {e.error_count()}")
    for i in e.errors():
           print(f"field : {i['loc']},type : {i['type']}, masg : {i['msg']}")

print(">>><<<"*10)

# ### Q10. `SecretStr`, `HttpUrl`, `ByteSize`, & `Json[T]` *(Medium — 9 Points — Step 4)*
# Create `AIProviderConfig(BaseModel)` with:
# - `endpoint: HttpUrl`
# - `api_key: SecretStr`
# - `max_memory: ByteSize`
# - `model_params: Json[dict[str, float]]`

# **Tasks:**
# 1. Instantiate `AIProviderConfig` with:
#    - `endpoint="https://api.example.com/v1/generate"`
#    - `api_key="sk-prod-very-secret-9876"`
#    - `max_memory="8GB"`
#    - `model_params='{"temperature": 0.2, "top_p": 0.95}'`
# 2. Print the config object and confirm `api_key` is masked (`**********`).
# 3. Print `cfg.api_key.get_secret_value()`, `str(cfg.endpoint)`, `cfg.max_memory.human_readable()`, and `type(cfg.model_params)` (`dict`).
# 4. Inside `try / except ValidationError`, verify invalid `endpoint="not-a-url"` and invalid JSON string `model_params="{bad json}"` are rejected.

from pydantic import BaseModel,ValidationError,Field,HttpUrl,ByteSize,SecretStr,Json

class AIproviderconfig(BaseModel):
    endpoint : HttpUrl
    api_key : SecretStr
    max_memory : ByteSize
    model_params : Json[dict[str,float]]

# **Tasks:**
# 1. Instantiate `AIProviderConfig` with:
#    - `endpoint="https://api.example.com/v1/generate"`
#    - `api_key="sk-prod-very-secret-9876"`
#    - `max_memory="8GB"`
#    - `model_params='{"temperature": 0.2, "top_p": 0.95}'`



a1 = AIproviderconfig(endpoint="https://api.example.com/v1/generate",api_key="sk-prod-very-secret-9876",max_memory="8GB",model_params = '{"temperature": 0.2, "top_p": 0.95}')
print(a1)

# 2. Print the config object and confirm `api_key` is masked (`**********`).

print(a1.api_key)

# 3. Print `cfg.api_key.get_secret_value()`, `str(cfg.endpoint)`, `cfg.max_memory.human_readable()`, and `type(cfg.model_params)` (`dict`).

print(a1.api_key.get_secret_value())
print(str(a1.endpoint))
print(a1.max_memory.human_readable())
print(type(a1.model_params))

# 4. Inside `try / except ValidationError`, verify invalid `endpoint="not-a-url"` and invalid JSON string `model_params="{bad json}"` are rejected.

try:
    AIproviderconfig(endpoint="not-a-url",api_key="sk-prod-very-secret-9876",max_memory="6GB",model_params='{"abc":3123df}')
except ValidationError as e:
    print(f"number of error : {e.error_count()}")
    for i in e.errors():
           print(f"field : {i['loc']},type : {i['type']}, masg : {i['msg']}")


print("->"*10)

# ### Q11. Serialization, `Enum` vs. `StrEnum` in `model_dump()`, & Export Filters *(Industry-Ready — 9 Points — Step 5)*
# A teammate asks why `json.dumps(model.model_dump())` crashes on one `Enum` model but succeeds on another. Build a model to prove and control all export behaviors:

# **Tasks:**
# 1. Define:
#    - Plain `class PlanEnum(Enum): FREE = "free"; PRO = "pro"`
#    - `class RoleStrEnum(StrEnum): STUDENT = "student"; MENTOR = "mentor"`
#    - `class UserAccount(BaseModel)` with `id: UUID`, `name: str`, `plan: PlanEnum`, `role: RoleStrEnum`, `bio: str | None = None`, `country: str = "India"`.
# 2. Instantiate `u = UserAccount(id="d15782d9-3d8f-4624-a88b-c8e836569df8", name="Ram", plan="pro", role="mentor", bio=None)`.
# 3. **Prove & Print:**
#    - What `u.model_dump()` produces (notice `plan` and `role` remain Enum instances).
#    - That `json.dumps(u.model_dump())` fails with `TypeError` (catch it in `try / except TypeError`), whereas `json.dumps(u.model_dump(mode="json"))` **succeeds**.
#    - What `u.model_dump_json(indent=2)` produces.
#    - The difference between `u.model_dump(exclude_none=True)` and `u.model_dump(exclude_unset=True)` (notice what happens to `bio` vs. `country`!).
# 4. Also create a second tiny model `PlainEnumUser(BaseModel)` with `model_config = ConfigDict(use_enum_values=True)` and `plan: PlanEnum` to show `model_dump()` emitting `"pro"` directly as a `str`.
import json
from pydantic import BaseModel,Field,ValidationError,Json,ConfigDict
from enum import Enum,StrEnum

class planEnum(Enum):
    FREE = "free"
    PRO = "pro"

class RoleStrEnum(StrEnum):
    STUDENT = "student"
    MENTOR = "mentor"

class UserAccount(BaseModel):
    id: UUID
    name: str
    plan: planEnum
    role: RoleStrEnum
    bio: str | None = None
    country: str = "India"

u = UserAccount(id = "d15782d9-3d8f-4624-a88b-c8e836569df8", name = "Ram", plan = "pro", role = "mentor", bio = None)
print(u.model_dump())
u1=u.model_dump()
print(type(u1["plan"]))
print(type(u1["role"]))


try:
    print(json.dumps(u.model_dump()))
except TypeError as e:
    print(e)


print(json.dumps(u.model_dump(mode="json")))

print(u.model_dump_json(indent=2))
print(u.model_dump(exclude_none=True))
print(u.model_dump(exclude_unset=True))

class plainenumuser(BaseModel):
    model_config = ConfigDict(use_enum_values=True)
    plan: planEnum



u2= plainenumuser(plan="pro")
print(u2.model_dump())



print("| ! |"*10)



# ### Q12. `TypeAdapter` on Raw JSON Arrays & In-Memory Python Lists *(Industry-Ready — 9 Points — Step 5)*
# You are given this raw JSON array string representing 3 student records:

# ```python
# raw_students_json = """
# [
#     {
#         "id": "d15782d9-3d8f-4624-a88b-c8e836569df8",
#         "name": "Eric Travis",
#         "date_of_birth": "1995-05-25",
#         "GPA": "3.0",
#         "course": "Computer Science",
#         "fees_paid": false
#     },
#     {
#         "id": "4c7b4c43-c863-4855-abc0-3657c078ce23",
#         "name": "Mark Smith",
#         "date_of_birth": "1996-02-10",
#         "GPA": "2.5",
#         "course": null,
#         "fees_paid": true
#     },
#     {
#         "id": "5cd9ad59-fcf1-462c-8863-282a9fb693e4",
#         "name": "Marissa Barker",
#         "date_of_birth": "1996-10-01",
#         "GPA": "3.5",
#         "course": "Biology",
#         "fees_paid": false
#     }
# ]
# """
# ```

# **Tasks:**
# 1. Create a `StudentRecord(BaseModel)` matching all 6 fields (`id: UUID`, `name: str`, `date_of_birth: date`, `GPA: float` with `ge=0.0, le=4.0`, `course: str | None = None`, `fees_paid: bool`).
# 2. Create `adapter = TypeAdapter(list[StudentRecord])` **once**, and parse `raw_students_json` using `adapter.validate_json(raw_students_json)`.
# 3. Verify `len(students) == 3` and print each student's name and `GPA`.
# 4. Export `"Mark Smith"` (whose `course` is `None`) using `model_dump(mode="json", exclude_none=True)` and verify `"course"` is removed from the dictionary.
# 5. Export the entire `students` list back into a formatted JSON string using `adapter.dump_json(students, indent=2).decode()`.
# 6. **In-Memory Python List Check:** Pass a Python `list[dict]` (not a JSON string!) with 1 valid student and 1 invalid student (`GPA=4.8`) to `adapter.validate_python(...)` inside `try / except ValidationError as e:` and print the exact failing `err["loc"]` index.



from pydantic import BaseModel,ValidationError,Field,Json,TypeAdapter
import json
from uuid import UUID
from datetime import date,datetime
from pathlib import Path


class studentrecord(BaseModel):
    id : UUID
    name : str
    date_of_birth : date
    GPA : float = Field(ge=0.0,le=4.0)
    course : str | None = None
    fees_paid : bool

read1 = Path(r'S:\vs_code\github_repository\FastApi\data\question_data.json').read_text()
print(read1)

a1 = TypeAdapter(list[studentrecord])
new=a1.validate_json(read1)

print(new)

print(len(new) == 3)


for i in new:
    print(f"name : {i.name} , gpa :{i.GPA}")

print("--"*10)

mark11=studentrecord(id="4c7b4c43-c863-4855-abc0-3657c078ce23",
name= "Mark Smith",date_of_birth="1996-02-10",GPA= "2.5",course=None,fees_paid = True)

print(mark11.model_dump(mode="json",exclude_none=True))


#  5. Export the entire `students` list back into a formatted JSON string using `adapter.dump_json(students, indent=2).decode()

stu = a1.dump_json(read1,indent=2).decode()
print(stu)