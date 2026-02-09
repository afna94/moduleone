from django.shortcuts import render

# Create your views here.


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from rest_framework.permissions import AllowAny
from .serializers import RegisterSerializer, LoginSerializer, UserSerializer





from .models import Leaf
from .serializers import LeafSerializer


class LeafListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        leaf = Leaf.objects.all()
        serializer = LeafSerializer(leaf, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = LeafSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class LeafDetailAPIView(APIView):
    permission_classes = [IsAdminUser]

    def get_object(self, id):
        try:
            return Leaf.objects.get(id=id)
        except Leaf.DoesNotExist:
            return None

    def put(self, request, id):
        leaf = self.get_object(id)
        if not leaf:
            return Response(
                {"error": "Leaf not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = LeafSerializer(leaf, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    def delete(self, request, id):
        leaf = self.get_object(id)
        if not leaf:
            return Response(
                {"error": "Leaf not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        leaf.delete()
        return Response(
            {"message": "Leaf deleted"},
            status=status.HTTP_204_NO_CONTENT
        )




class RegisterView(APIView):
    """Register new user"""
    permission_classes = [AllowAny]
    
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        
        if serializer.is_valid():
            user = serializer.save()
            token = Token.objects.create(user=user)
            
            return Response({
                'message': 'User created successfully',
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email
                },
                'token': token.key
            }, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):
    """Login user"""
    permission_classes = [AllowAny]
    
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        
        if serializer.is_valid():
            username = serializer.validated_data['username']
            password = serializer.validated_data['password']
            
            user = authenticate(username=username, password=password)
            
            if user:
                token, created = Token.objects.get_or_create(user=user)
                
                return Response({
                    'message': 'Login successful',
                    'user': {
                        'id': user.id,
                        'username': user.username,
                        'email': user.email
                    },
                    'token': token.key
                }, status=status.HTTP_200_OK)
            
            return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


