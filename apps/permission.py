from rest_framework.permissions import BasePermission
from rest_framework.permissions import SAFE_METHODS


class IsAuthenticatedOrReadOnlyCustom(BasePermission):

    def has_permission(self, request, view):


        if request.method in SAFE_METHODS:
            return True

        if request.method == "POST":
            return request.user and request.user.is_authenticated

        return True

    def has_object_permission(self, request, view, obj):


        if request.method in SAFE_METHODS:
            return True


        if request.method == "DELETE":
            return request.user.is_staff


        return (
            obj.author == request.user
            or request.user.is_staff
        )