from rest_framework import serializers
from .models import HealthReport ,WaterReport ,User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id','username','role']

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'role']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        role = validated_data.get('role', 'community')
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            role = role
        )
        if role == 'admin':
            user.is_staff = True
            user.is_superuser = True   # optional, only if you want full admin rights
            user.save()
        return user
    
    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
          raise serializers.ValidationError("Email already registered.")
        return value
    

class HealthReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = HealthReport
        fields = '__all__'


class WaterReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = WaterReport
        fields = '__all__'
    