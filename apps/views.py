from django.db.models import Count
from django_filters.rest_framework import DjangoFilterBackend


from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from .models import Post, Like
from .serializers import PostSerializer
from apps.permission import IsAuthenticatedOrReadOnlyCustom


class PostViewSet(ModelViewSet):

    queryset = Post.objects.all()

    serializer_class = PostSerializer

    permission_classes = [IsAuthenticatedOrReadOnlyCustom]

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter
    ]

    filterset_fields = {
        'category': ['exact'],
        'tags__name': ['exact'],
        'tags__id': ['exact'],
    }

    search_fields = [
        'title',
        'content'
    ]

    ordering_fields = [
        'created_at',
        'views_count'
    ]

    ordering = ['-created_at']

    def get_queryset(self):
        return Post.objects.select_related(
            'author',
            'category'
        ).prefetch_related(
            'tags'
        ).annotate(
            likes_count=Count('likes')
        )

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()

        instance.views_count += 1
        instance.save()

        serializer = self.get_serializer(instance)

        return Response(serializer.data)

    @action(
        detail=True,
        methods=['post'],
        permission_classes=[IsAuthenticated]
    )
    def like(self, request, pk=None):

        post = self.get_object()

        like = Like.objects.filter(
            user=request.user,
            post=post
        )

        if like.exists():
            like.delete()

            return Response({
                'message': 'Like removed'
            })

        Like.objects.create(
            user=request.user,
            post=post
        )

        return Response({
            'message': 'Post liked'
        })

    @action(
        detail=False,
        methods=['get'],
        permission_classes=[IsAuthenticated]
    )
    def my_posts(self, request):

        posts = self.get_queryset().filter(
            author=request.user
        )

        serializer = self.get_serializer(
            posts,
            many=True
        )

        return Response(serializer.data)