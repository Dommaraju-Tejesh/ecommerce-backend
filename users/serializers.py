from django.contrib.auth.models import User
from rest_framework import serializers

class UserSerializer(serializers.ModelSerializer):
    name = serializers.SerializerMethodField()
    isAdmin = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'name',
            'isAdmin',
        ]

    def get_name(self, obj):
        name = obj.first_name
        if name == "":
            name = obj.username
        return name

    def get_isAdmin(self, obj):
        return obj.is_staff
