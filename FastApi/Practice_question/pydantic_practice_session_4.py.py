"""
PYDANTIC PRACTICE WORKSHEET
Topics: Literal, StrEnum, UUID, PastDate, FutureDate, AwareDatetime,
SecretStr, HttpUrl, EmailStr, FilePath, ByteSize, and Json.

Instructions:
1. Solve each question by writing your code below its TODO section.
2. Create at least one valid object and test at least two invalid inputs.
3. Use try/except ValidationError for invalid inputs.
4. Do not look for solutions here - this file contains questions only.

Simple Marathi (Vidarbha style):
प्रत्येक प्रश्न स्वतः सोडवायचा. आधी valid data टाकून बघा,
मग invalid data देऊन validation error कसा येतो ते तपासा.
"""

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


# Q3. UUID - Unique Employee ID
# Create an Employee model with:
#   employee_id: UUID
#   name: str
# Pass a valid UUID as a string.
# Test an invalid UUID string.
# Explain in a comment why UUID is useful for unique identifiers.
# TODO: Write your code below.


# Q4. PastDate - Date of Birth
# Create a Student model with:
#   name: str
#   date_of_birth: PastDate
# Test a date in the past and a date in the future.
# TODO: Write your code below.


# Q5. FutureDate - Event Booking
# Create an Event model with:
#   event_name: str
#   event_date: FutureDate
# Test one future date and one past date.
# TODO: Write your code below.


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


# Q7. SecretStr - Login Credentials
# Create a Login model with:
#   username: str
#   password: SecretStr
# Print the model and observe how the password is displayed.
# Then use get_secret_value() to access the original password.
# TODO: Write your code below.


# Q8. HttpUrl and EmailStr - User Profile
# Create a UserProfile model with:
#   name: str
#   email: EmailStr
#   website: HttpUrl
# Test one valid profile.
# Test invalid email and website values separately.
# TODO: Write your code below.


# Q9. FilePath - Existing File Validation
# Create a Document model with:
#   file_path: FilePath
# Test it with the path of an existing file on your computer.
# Test it with a path that does not exist.
# Tip: You can create a small test file first, or use this Python file's path:
#      __file__
# TODO: Write your code below.


# Q10. ByteSize - Upload Size
# Create an Upload model with:
#   filename: str
#   size: ByteSize
# Pass values such as "500KB", "6MB", and "2GB".
# Print the parsed size and its human_readable() value.
# Also print the size in bytes.
# TODO: Write your code below.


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
