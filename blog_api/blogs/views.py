from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import *
from .serializers import *
from .permissions import IsOwner
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework import generics


# Create your views here.

class PostViewSet(viewsets.ModelViewSet):
    serializer_class=PostSerializer
    
    filter_backends=[
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
    ]

    search_fields=[
        'title',
        'content',
    ]

    ordering_fields=[
        'created_at',
        'title'
    ]

    def get_queryset(self):
        return Post.objects.filter(
            user=self.request.user
        )
    
    def perform_create(self,serializer):
        serializer.save(
            user=self.request.user
        )

    @action(detail=True, methods=['POST'])
    def like(self,request,pk=None):
        post=self.get_object()
        Like.objects.get_or_create(
            post=post,
            user=request.user
        )
        return Response({'status':'post liked'}, status=status.HTTP_200_OK)
    

    @action(detail=True, methods=['POST'])
    def comment(self,request,pk=None):
        post=self.get_object()
        serializer=CommentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(
                post=post,
                user=request.user
            )
            return Response({'status':'comment added'}, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        

    def get_permissions(self):
        if self.action in [
            'update',
            'partial_update',
            'destroy'
        ]:
            return [IsAuthenticated(), IsOwner()]
        return [IsAuthenticated()]
        


class RegisterViewSet(generics.CreateAPIView):
    serializer_class=UserSerializer
    queryset=User.objects.all()
    permission_classes=[]



