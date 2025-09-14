from rest_framework import permissions


class CheckOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        owner_fields = ['client', 'freelancer', ]
        for field in owner_fields:
            if hasattr(obj, field) and getattr(obj, field) == request.user:
                return True
        return False

class CheckUserReview(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'Client'

class CheckProjectOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.client == request.user
