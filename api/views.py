from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import TravelGuide,Traveler
from .serializers import(
    TravelGuideSerializer,
    TravelerSerializer,
    TraveleGuideDetailSerializer,

)
from .permissions import(
    IsAdmin,
    IsGuide,
    IsTraveler,
    IsGuideOwner
)
from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import EmailTokenObtainPairSerializer

class EmailTokenObtainPairView(TokenObtainPairView):
    serializer_class = EmailTokenObtainPairSerializer

#Travel Guide Viewset
class TravelGuideViewSet(viewsets.ModelViewSet):
    queryset = TravelGuide.objects.all()
    serializer_class = TravelGuideSerializer
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return TraveleGuideDetailSerializer
        return TravelGuideSerializer
    
    def get_user_role(self):
        user = self.request.user
        if hasattr(user, 'userprofile'):
            return user.userprofile.role
        return None
    
    #Permission Logic
    def get_permissions(self):
        user = self.request.user
        if not user.is_authenticated:
            return [IsAuthenticated()]
        if not hasattr(user, 'userprofile'):
            return [IsAuthenticated()]
        role = user.userprofile.role

        if role == 'ADMIN':
            return [IsAuthenticated()]
        
        if role == 'GUIDE':
            return [IsAuthenticated(), IsGuide(), IsGuideOwner()]
        #Traveler Is not modify  Guide
        return [IsAuthenticated()]

    #Guide can see only own profile
    def get_queryset(self):
        user = self.request.user

        if not user.is_authenticated or not hasattr(user, 'userprofile'):
            return TravelGuide.objects.none()
        role = user.userprofile.role

        if role == 'ADMIN':
            return TravelGuide.objects.all()
        
        if role == 'GUIDE':
            return TravelGuide.objects.filter(account=user)
        #Traveler ==> view only
        return TravelGuide.objects.filter(availability=True)


#Traveler Viewset
class TravelerViewSet(viewsets.ModelViewSet):
    queryset = Traveler.objects.all()
    serializer_class = TravelerSerializer
    permission_classes = [IsAuthenticated]

    def get_user_role(self):
        user = self.request.user
        if hasattr(user, 'userprofile'):
            return user.userprofile.role
        return None


#permission Logic
    def get_queryset(self):
        user = self.request.user

        if user.role == 'ADMIN':
            return Traveler.objects.all()
        
        if user.role == 'TRAVELER':
            return Traveler.objects.filter(account=user)
        
        #Guide can see assigned travelers only
        if user.role == 'GUIDE':
            return Traveler.objects.filter(travel_guide__account=user)
        return Traveler.objects.none()
