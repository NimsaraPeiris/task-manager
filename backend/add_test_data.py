from app.database.connection import SessionLocal, Base, engine
from app.models.user import User
from app.models.task import Task
import bcrypt

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

# Create a new database session
db = SessionLocal()

try:
    # Create a test user with PROPERLY HASHED password
    password = "test123"
    # Hash the password properly
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt)
    
    test_user = User(
        email="test@ex.com",
        hashed_password=hashed_password.decode('utf-8'),  # Store the hash, not plain text!
    )

    db.add(test_user)
    db.commit()
    db.refresh(test_user)  # Refresh to get the id

    # Create some test tasks for the user
    tasks = [
        Task(title="Task 1", description="This is task 1", user_id=test_user.id),
        Task(title="Task 2", description="This is task 2", user_id=test_user.id),
        Task(title="Task 3", description="This is task 3", user_id=test_user.id),
    ]

    for task in tasks:
        db.add(task)

    db.commit()
    print(f"Added test user with id {test_user.id} and {len(tasks)} tasks.")
    print(f"Password hash (first 30 chars): {hashed_password.decode('utf-8')[:30]}...")

finally:
    db.close()