from django.shortcuts import render, get_object_or_404
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from rest_framework.views import APIView
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.pagination import PageNumberPagination
from rest_framework.filters import OrderingFilter, SearchFilter
from accounts.models import User
from .models import*
from .serializers import*
from django.db.models import Q
from .permissions import IsOwnerOrReadOnly, IsRequestOwnerOrReciever


class PaginatorClass(PageNumberPagination):
    page_size = 5



class CategoryViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated, IsAdminUser]
    serializer_class = CategorySerializer
    queryset = Category.objects.all()


class BookView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = BookSerializer

    def get_queryset(self):
        return Book.objects.filter(owner = self.request.user)

    pagination_class = PaginatorClass

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]

    filterset_fields = ['category', 'status']
    search_fields = ['title', 'author', 'caption']
    ordering_fields = ['release_date', 'created_at']
    ordering = ['-created_at']


    def perform_create(self, serializer):
        serializer.save(owner = self.request.user)


class BookDetail(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsOwnerOrReadOnly]
    serializer_class = BookSerializer

    def get_queryset(self):
        return Book.objects.filter(owner = self.request.user)

    def perform_destroy(self, instance):
        if Requests.objects.filter(book = instance, status = 'pending').exists():
            return Response({'error': "You cant delete book that has"}, status=status.HTTP_403_FORBIDDEN)

        instance.delete()

    



class RequestBook(APIView):
    def post(self, request, pk):
        book = get_object_or_404(Book, pk = pk)

        if not book.is_active:
            return Response({'error': "You cant borrow book that is not active"}, status=status.HTTP_403_FORBIDDEN)

        serializer = RequestsSerializer(data = request.data)
        serializer.is_valid(raise_exception=True)

        serializer.save(book = book, user = request.user)

        return Response({'message':f'Request created for book:{book.title}'}, status=status.HTTP_201_CREATED)


    def get(self, request, pk):
        book = get_object_or_404(Book, pk = pk)

        serializer = RequestsSerializer(book)

        return Response(serializer.data, status=status.HTTP_200_OK)



class MyRequests(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return Requests.objects.filter(
            Q(user = self.request.user) | Q(book__owner = self.request.user)
        )


class RequestDetail(generics.RetrieveUpdateAPIView):    
    permission_classes = [IsRequestOwnerOrReciever]
    serializer_class = RequestsSerializer


    def perform_update(self, serializer):

        old_status = serializer.instance.status
        new_status = serializer.validated_data.get('status')

        allowed_transitions = {
            'pending': ['accepted', 'rejected'],
            'accepted': [],
            'rejected': []
        }

        if new_status not in allowed_transitions.get(old_status, []):
            raise serializers.ValidationError({
                'status': f'Cannot change status from {old_status} to {new_status}.'
            })

        serializer.save()




