from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny

from .models import Post
from .serializers import PostSerializer
from .permissions import (
    IsAuthorOrReadOnly,
    IsAuthorOrAdmin,
    IsModeratorOrAdmin
)

class PostViewSet(viewsets.ModelViewSet):
    serializer_class = PostSerializer
    queryset = Post.objects.all()

    def get_permissions(self):
        if self.action == "create":
            return [IsAuthenticated()]

        if self.action in ["update", "partial_update"]:
            return [IsAuthenticated(), IsAuthorOrReadOnly()]

        if self.action == "destroy":
            return [IsAuthenticated(), IsAuthorOrAdmin()]

        if self.action == "publish":
            return [IsModeratorOrAdmin()]

        return [AllowAny()]

    # GET /api/posts/
    def get_queryset(self):
        if self.request.user.is_authenticated and self.request.user.is_staff:
            return Post.objects.all()
        return Post.objects.filter(is_published=True)

    # POST /api/posts/
    def perform_create(self, serializer):
        serializer.save(author=self.request.user, is_published=False)

    # POST /api/posts/<id>/publish/
    @action(detail=True, methods=["post"])
    def publish(self, request, pk=None):
        post = self.get_object()

        post.is_published = True
        post.save()

        return Response(
            {"status": "post published"},
            status=status.HTTP_200_OK
        )