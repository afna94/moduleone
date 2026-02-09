from rest_framework import serializers
from .models import Leaf
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password


class LeafSerializer(serializers.ModelSerializer):

    def validate_size(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Size must be greater than 0"
            )
        return value

    class Meta:
        model = Leaf
        fields = '__all__'




class RegisterSerializer(serializers.ModelSerializer):
    """Simple user registration"""
    password = serializers.CharField(write_only=True, min_length=8)
    password2 = serializers.CharField(write_only=True)
    email = serializers.EmailField(required=True)  # Add this!
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password2']
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Passwords don't match"})
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user


class UserSerializer(serializers.ModelSerializer):
    """Display user info"""
    class Meta:
        model = User
        fields = ['id', 'username', 'email']


class LoginSerializer(serializers.Serializer):
    """User login"""
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)