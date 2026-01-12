from rest_framework.permissions import BasePermission, SAFE_METHODS
#Admin 
class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            request.user.role == 'ADMIN'
        )
    
#Travel Guide   
class IsGuide(BasePermission):
    def has_permission(self, request, view):
        return(
            request.user.is_authenticated and
            request.user.role == 'GUIDE'
        )
    
#Traveler
class IsTraveler(BasePermission):
    def has_permission(self, request, view):
        return(
            request.user.is_authenticated and
            request.user.role == 'TRAVELER'
        )

#Role Based Authentication 
class IsGuideOwner(BasePermission):
    """
    Guide can only access his own TravelGuide profile
    Admin can access all
    """
    def has_object_permission(self, request, view, obj):
        if request.user.role == 'ADMIN':
            return True
        return obj.account == request.user

