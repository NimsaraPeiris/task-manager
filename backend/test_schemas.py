from app.schemas.user import UserCreate, UserResponse, UserLogin
from app.schemas.task import TaskCreate, TaskResponse, TaskUpdate
from app.utils.auth import get_password_hash, verify_password
from datetime import datetime, timezone

def test_schemas():
    print("=== Testing Pydantic Schemas ===\n")
    
    # Test User schemas
    print("1. User Create Schema:")
    user_data = {
        "email": "john@example.com",
        "password": "securepassword123"
    }
    user_create = UserCreate(**user_data)
    print(f"   Valid user data: {user_create}")
    
    # Test User Response Schema
    print("\n2. User Response Schema:")
    user_response_data = {
        "id": 1,
        "email": "john@example.com",
        "is_active": True,
        "created_at": datetime.now(timezone.utc)  # Fixed: Use timezone-aware datetime
    }
    user_response = UserResponse(**user_response_data)
    print(f"   User response: {user_response}")
    
    # Test Task schemas
    print("\n3. Task Create Schema:")
    task_data = {  # Fixed: This should be a dictionary, not a class
        "title": "Learn Pydantic",
        "description": "Understand data validation"
    }
    task_create = TaskCreate(**task_data)  # Fixed: Use task_data instead of TaskUpdate
    print(f"   Task create: {task_create}")
    
    # Test Task Update Schema (partial updates)
    print("\n4. Task Update Schema (partial):")
    task_update_data = {
        "completed": True
    }
    task_update = TaskUpdate(**task_update_data)
    print(f"   Task update: {task_update}")
    
    # Test password hashing
    print("\n5. Password Hashing:")
    password = "mysecretpassword"
    hashed = get_password_hash(password)
    is_valid = verify_password(password, hashed)
    print(f"   Original: {password}")
    print(f"   Hashed: {hashed[:30]}...")
    print(f"   Verification: {is_valid}")
    
    # Test validation errors
    print("\n6. Schema Validation (should show errors):")
    try:
        invalid_user = UserCreate(email="invalid-email", password="123")
        print(f"   This shouldn't print: {invalid_user}")
    except Exception as e:
        print(f"   Expected validation error: {str(e)[:100]}...")

if __name__ == "__main__":
    test_schemas()