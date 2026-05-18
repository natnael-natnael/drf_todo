from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import TodoSerializer
from . import models
from rest_framework import status

# serializer
class TodoListCreatView(APIView):
    def get(self,request):
        todolist = models.Todo.objects.all()
        serializer = TodoSerializer(todolist,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    def post(self,request):
        serializer = TodoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"congrat todo created successfully","data":serializer.data},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


class TodoRetreveUpdateDeleteView(APIView):
    def get(self,request,pk):
        todo = models.Todo.objects.get(pk=pk)
        if not todo:
            return Response({"message":"todo not found"},status=status.HTTP_404_NOT_FOUND)
        serializer  = TodoSerializer(todo,)
        return Response(serializer.data,status=status.HTTP_200_OK)

    def delete(self,request,pk):
        todo = models.Todo.objects.get(pk=pk)
        todo.delete()
        return Response({"message":"todo deleted successfully"},status=status.HTTP_200_OK)
    def put(self,request,pk):
        todo  = models.Todo.objects.get(pk=pk)
        if not todo:
            return Response({"message":"todo not found"},status=status.HTTP_404_NOT_FOUND)
        serializer = TodoSerializer(todo,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"todo updated successfully","data":serializer.data},status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


# CURD Operations HTTP methods
# Create - POST ✅
# Update - PUT/PATCH ___
# Delete - DELETE ✅
# Retrieve - GET ✅
# List - GET✅