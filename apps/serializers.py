from rest_framework.fields import ListField, CharField, IntegerField, SerializerMethodField
from rest_framework.relations import StringRelatedField
from rest_framework.serializers import ModelSerializer

from .models import Post, Tag, Category, Like


class CategorySerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"


class TagSerializer(ModelSerializer):
    class Meta:
        model = Tag
        fields = "__all__"


class PostSerializer(ModelSerializer):

    tags = ListField(
        child=CharField(),
        write_only=True
    )

    likes_count = IntegerField(read_only=True)

    is_liked = SerializerMethodField()

    author = StringRelatedField(read_only=True)

    views_count = IntegerField(read_only=True)

    category_name = CharField(
        source='category.name',
        read_only=True
    )

    class Meta:
        model = Post
        fields = [
            'id',
            'author',
            'category',
            'category_name',
            'title',
            'content',
            'tags',
            'created_at',
            'views_count',
            'likes_count',
            'is_liked',
        ]

    def get_is_liked(self, obj):
        request = self.context.get('request')

        if request and request.user.is_authenticated:
            return obj.likes.filter(user=request.user).exists()

        return False

    def create(self, validated_data):
        tags_data = validated_data.pop('tags', [])

        post = Post.objects.create(
            author=self.context['request'].user,
            **validated_data
        )

        for tag_name in tags_data:
            tag, _ = Tag.objects.get_or_create(
                name=tag_name.lower()
            )
            post.tags.add(tag)

        return post

    def update(self, instance, validated_data):
        tags_data = validated_data.pop('tags', None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save()

        if tags_data is not None:
            instance.tags.clear()

            for tag_name in tags_data:
                tag, _ = Tag.objects.get_or_create(
                    name=tag_name.lower()
                )
                instance.tags.add(tag)

        return instance