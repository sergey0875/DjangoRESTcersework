from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny

from users.models import CustomUser
from users.serializers import UsersSerializer


class UsersCreateAPIView(CreateAPIView):
    serializer_class = UsersSerializer
    queryset = CustomUser.objects.all()
    permission_classes=(AllowAny,)
    authentication_classes = []

    def perform_create(self, serializer):
        user = serializer.save(is_active=True)
        user.set_password(user.password)
        user.save()

