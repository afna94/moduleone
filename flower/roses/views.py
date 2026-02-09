from django.shortcuts import render

# Create your views here.


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, IsAdminUser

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
