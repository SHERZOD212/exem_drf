
from django.contrib.auth import get_user_model
from django.db.models import Model, CharField, SlugField, ForeignKey, CASCADE, ManyToManyField, TextField, \
    DateTimeField, PositiveIntegerField, UniqueConstraint
from django.utils.text import slugify

User = get_user_model()


class Category(Model):
    name = CharField(max_length=255, unique=True)
    slug = SlugField(unique=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Tag(Model):
    name = CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Post(Model):
    author = ForeignKey(
        User,
        on_delete=CASCADE
    )

    category = ForeignKey(
        Category,
        on_delete=CASCADE,
        related_name="posts"
    )

    tags = ManyToManyField(
        Tag,
        blank=True
    )

    title = CharField(max_length=255)
    content = TextField()

    created_at = DateTimeField(auto_now_add=True)

    views_count = PositiveIntegerField(default=0)

    def __str__(self):
        return self.title


class Like(Model):
    user = ForeignKey(
        User,
        on_delete=CASCADE
    )

    post = ForeignKey(
        Post,
        on_delete=CASCADE,
        related_name='likes'
    )

    created_at = DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            UniqueConstraint(
                fields=['user', 'post'],
                name='unique_user_post_like'
            )
        ]

    def __str__(self):
        return f"{self.user} -> {self.post}"