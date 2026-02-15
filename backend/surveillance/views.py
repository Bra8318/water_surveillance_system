from rest_framework import generics,permissions,status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from .models import HealthReport, WaterReport, User
from .serialize import HealthReportSerializer, WaterReportSerializer, RegisterSerializer,UserSerializer
from .ai_model import predict_outbreak
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated,IsAdminUser
from django.core.mail import send_mail
from django.conf import settings



 
class UserRoleView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({'role': request.user.role})

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save() 
        self.send_confirmation_email(user)
        return Response({'message': 'User registered successfully'}, status=status.HTTP_201_CREATED)

    def send_confirmation_email(self, user):
        subject = "Welcome to Water Health System"
        message = f"Hi {user.username},\n\nThanks for registering as a {user.role}. Your account has been created successfully!"
        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [user.email])

class HealthReportCreate(generics.CreateAPIView):
    queryset = HealthReport.objects.all()
    serializer_class = HealthReportSerializer
    permission_classes = [permissions.IsAuthenticated]

class WaterReportCreate(generics.CreateAPIView):
    queryset = WaterReport.objects.all()
    serializer_class = WaterReportSerializer
    permission_classes = [permissions.IsAuthenticated]

class HealthReportList(generics.ListAPIView):
    queryset = HealthReport.objects.all()
    serializer_class = HealthReportSerializer
    permission_classes = [permissions.IsAuthenticated]

class WaterReportList(generics.ListAPIView):
    queryset = WaterReport.objects.all()
    serializer_class = WaterReportSerializer
    permission_classes = [permissions.IsAuthenticated]




@api_view(['GET'])
def home(request):
    return Response({
        "message": "Welcome to the Water Health System API",
        "available_endpoints": [
            "/tokens/",
            "/token/refresh/",
            "/healthreports/",
            "/healthreports/create/",
            "/waterreports/",
            "/waterreports/create/",
            "/predict/"
        ]
    })

@api_view(['GET'])
@permission_classes([IsAdminUser])
def admin_users(request):
    users = User.objects.all()
    serializer = UserSerializer(users, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([IsAdminUser])
def admin_reports(request):
    health_reports = HealthReport.objects.all()
    water_reports = WaterReport.objects.all()
    combined = list(health_reports) + list(water_reports)
    combined.sort(key=lambda r: r.timestamp, reverse=True)

    return Response({
        "health": HealthReportSerializer(health_reports, many=True).data,
        "water": WaterReportSerializer(water_reports, many=True).data
    })

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def outbreak_prediction(request):
    prediction = predict_outbreak()
    return Response(prediction)
