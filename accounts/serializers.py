from rest_framework import serializers
from .models import User
from django.contrib.auth import authenticate

class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length = 150)
    password = serializers.CharField(write_only = True)


    def validate_username(self, value):
        if User.objects.filter(username = value).exists():
            raise serializers.ValidationError(
                "user with this username alredy exists"
            )

        return value

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)

        return user



class LoginSerializer(serializers.Serializer):
    username = serializers.CharField(max_length = 150)
    password = serializers.CharField(write_only = True)


    def validate(self, attrs):
        user = authenticate(**attrs)

        if not user:
            raise serializers.ValidationError(
                "wrong password or login"
            )

        attrs['user'] = user
        return attrs
        

