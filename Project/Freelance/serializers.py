from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import Skill, Network, Category, Project, Offer, Review

User = get_user_model()


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = "__all__"


class NetworkSerializer(serializers.ModelSerializer):
    class Meta:
        model = Network
        fields = "__all__"


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'


class UserSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "first_name", "last_name"]


class UserDetailSerializer(serializers.ModelSerializer):
    skills = SkillSerializer(many=True, read_only=True)
    networks = NetworkSerializer(many=True, read_only=True)

    class Meta:
        model = User
        fields = [
            "first_name", "last_name",
            "id", "username", "email",
            "role", "bio", "avatar",
            "skills", "networks",
        ]


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"


class ProjectListSerializer(serializers.ModelSerializer):
    client = UserSimpleSerializer(read_only=True)
    category = CategorySerializer(read_only=True)

    class Meta:
        model = Project
        fields = ["id", "title", "budget", "status", "category", "client"]


class ProjectDetailSerializer(serializers.ModelSerializer):
    client = UserSimpleSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    skills_required = SkillSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = [ "id", "title", "description", "budget","deadline", "status", "category",
                   "skills_required", "client", "created_at",]



class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = "__all__"



class OfferSerializer(serializers.ModelSerializer):
    freelancer = UserSimpleSerializer(read_only=True)

    class Meta:
        model = Offer
        fields = "__all__"


class ReviewSerializer(serializers.ModelSerializer):
    reviewer = UserSimpleSerializer(read_only=True)
    target = UserSimpleSerializer(read_only=True)
    class Meta:
        model = Review
        fields = "__all__"
