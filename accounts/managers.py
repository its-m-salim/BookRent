from django.contrib.auth.models import BaseUserManager
from django.contrib.auth.hashers import make_password


class CustomUserManager(BaseUserManager):
    def _create_user_object(self, username, password, **extra_fields):
        if not username:
            raise ValueError("The given username must be set")
        username = self.normalize_email(username)
        
        user = self.model(username = username, **extra_fields)
        user.password = make_password(password)
        user.save(using=self._db)
        print("User created", user)
        return user


    def create_user(self, username, password, **extra_fields):
        print(f"Creatating user {username} {password} with extra fields: ", extra_fields)
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)
        return self._create_user_object(username, password, **extra_fields)



    def create_superuser(self, username, password, **extra_fields):
        print(f"Creatating superuser {username} {password} with extra fields: ", extra_fields)
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")

        return self._create_user_object(username, password, **extra_fields)