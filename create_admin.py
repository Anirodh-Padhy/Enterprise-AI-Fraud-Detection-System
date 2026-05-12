from src.auth import register_user

success = register_user(
    "admin",
    "admin123",
    "admin"
)

if success:
    print("Admin Created Successfully")
else:
    print("Admin Already Exists")