from rest_framework.serializers import ModelSerializer
from .models import *
from datetime import  datetime
from rest_framework import serializers

class CategorySerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class BookSerializer(ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'
        read_only_fields = ['owner', 'created_at', 'status']

    def validate_release_date(self, value):
        if value > datetime.now().year:
            raise serializers.ValidationError(
                "Release date cant be in the future"
            )
        return value


class RequestsSerializer(ModelSerializer):
    class Meta:
        model = Requests
        fields = '__all__'
        read_only_fields = ['created_at', 'accepted_at', 'status', 'book']

