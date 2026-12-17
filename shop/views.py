from rest_framework import viewsets, permissions, filters, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from django.contrib.auth.models import User
from drf_spectacular.utils import extend_schema, OpenApiParameter
from .models import Category, Pet, Review
from .serializers import (
    CategorySerializer, PetSerializer, ReviewSerializer,
    UserRegistrationSerializer
)


from drf_spectacular.utils import extend_schema, OpenApiParameter
from rest_framework import serializers

@extend_schema(
    tags=['Authentication'],
    request=UserRegistrationSerializer,
    responses={
        201: OpenApiParameter(name='message', type=str, description='Сообщение об успехе'),
        400: serializers.Serializer,
    },
    description="Регистрация нового пользователя. Требует username, email, password и password_confirm."
)
@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def register_view(request):
    """Регистрация нового пользователя"""
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(
            {'message': 'Пользователь успешно зарегистрирован'},
            status=status.HTTP_201_CREATED
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(tags=['Categories'])
class CategoryViewSet(viewsets.ModelViewSet):
    """
    CRUD для категорий животных.
    GET /api/categories/ - список (публичный)
    POST /api/categories/ - создать (только авторизованные)
    GET /api/categories/{id}/ - детали (публичный)
    PUT /api/categories/{id}/ - обновить (только авторизованные)
    DELETE /api/categories/{id}/ - удалить (только авторизованные)
    """
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'description']

    def get_permissions(self):
        """Разрешаем чтение всем, запись — только авторизованным"""
        if self.action in ['list', 'retrieve']:
            permission_classes = [permissions.AllowAny]
        else:
            permission_classes = [permissions.IsAuthenticated]
        return [permission() for permission in permission_classes]


@extend_schema(tags=['Pets'])
class PetViewSet(viewsets.ModelViewSet):
    """
    CRUD для животных.
    GET /api/pets/ - список с пагинацией (публичный)
    POST /api/pets/ - создать (только авторизованные)
    GET /api/pets/{id}/ - детали (публичный)
    PUT /api/pets/{id}/ - обновить (только авторизованные)
    DELETE /api/pets/{id}/ - удалить (только авторизованные)
    """
    queryset = Pet.objects.all()
    serializer_class = PetSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'breed', 'description']
    ordering_fields = ['price', 'age_months', 'created_at']
    ordering = ['-created_at']

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            permission_classes = [permissions.AllowAny]
        else:
            permission_classes = [permissions.IsAuthenticated]
        return [permission() for permission in permission_classes]


@extend_schema(tags=['Reviews'])
class ReviewViewSet(viewsets.ModelViewSet):
    """
    CRUD для отзывов.
    GET /api/reviews/ - список (публичный)
    POST /api/reviews/ - создать (только авторизованные)
    GET /api/reviews/{id}/ - детали (публичный)
    PUT /api/reviews/{id}/ - обновить (только авторизованные, только свой отзыв)
    DELETE /api/reviews/{id}/ - удалить (только авторизованные, только свой отзыв)
    """
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['comment', 'pet__name']

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            permission_classes = [permissions.AllowAny]
        else:
            permission_classes = [permissions.IsAuthenticated]
        return [permission() for permission in permission_classes]

    def get_queryset(self):
        """Фильтрация отзывов по pet_id через query parameter"""
        queryset = super().get_queryset()
        pet_id = self.request.query_params.get('pet_id')
        if pet_id:
            queryset = queryset.filter(pet_id=pet_id)
        return queryset

    def perform_update(self, serializer):
        """Разрешаем редактировать только свой отзыв"""
        review = self.get_object()
        if review.author != self.request.user:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("Вы можете редактировать только свои отзывы")
        serializer.save()

    def perform_destroy(self, instance):
        """Разрешаем удалять только свой отзыв"""
        if instance.author != self.request.user:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("Вы можете удалять только свои отзывы")
        instance.delete()