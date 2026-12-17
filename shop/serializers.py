from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Category, Pet, Review


class UserRegistrationSerializer(serializers.ModelSerializer):
    """Сериализатор для регистрации пользователя"""
    password = serializers.CharField(write_only=True, min_length=8)
    password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password_confirm']

    def validate(self, data):
        if data['password'] != data['password_confirm']:
            raise serializers.ValidationError("Пароли не совпадают")
        return data

    def create(self, validated_data):
        validated_data.pop('password_confirm')
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )
        return user


class CategorySerializer(serializers.ModelSerializer):
    """Сериализатор для категории"""
    pets_count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'created_at', 'pets_count']

    def get_pets_count(self, obj):
        return obj.pets.count()


class PetSerializer(serializers.ModelSerializer):
    """Сериализатор для животного"""
    category_name = serializers.CharField(source='category.name', read_only=True)
    reviews_count = serializers.SerializerMethodField()
    average_rating = serializers.SerializerMethodField()

    class Meta:
        model = Pet
        fields = [
            'id', 'name', 'category', 'category_name', 'breed', 
            'age_months', 'price', 'description', 'is_available', 
            'created_at', 'reviews_count', 'average_rating'
        ]

    def get_reviews_count(self, obj):
        return obj.reviews.count()

    def get_average_rating(self, obj):
        reviews = obj.reviews.all()
        if reviews:
            return round(sum(r.rating for r in reviews) / len(reviews), 1)
        return None


class ReviewSerializer(serializers.ModelSerializer):
    """Сериализатор для отзыва"""
    author_username = serializers.CharField(source='author.username', read_only=True)
    pet_name = serializers.CharField(source='pet.name', read_only=True)

    class Meta:
        model = Review
        fields = [
            'id', 'pet', 'pet_name', 'author', 'author_username', 
            'rating', 'comment', 'created_at'
        ]
        read_only_fields = ['author']

    def create(self, validated_data):
        validated_data['author'] = self.context['request'].user
        return super().create(validated_data)