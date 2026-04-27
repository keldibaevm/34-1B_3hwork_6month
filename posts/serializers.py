from rest_framework import serializers
from .models import Post

class PostSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source='author.username')
    class Meta:
        model = Post
        fields = ["title", "text", "author", "is_published", "created_at"]
        read_only_fields = ["author", "created_at", "is_published"]