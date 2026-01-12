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

#Travel Guide Viewset
class TravelGuideViewSet(viewsets.ModelViewSet):
    queryset = TravelGuide.objects.all()
    serializer_class = TravelGuideSerializer
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return TraveleGuideDetailSerializer
        return TravelGuideSerializer
    
    #Perission Logic
    def get_permissions(self):
        if self.request.user.role == 'ADMIN':
            return [IsAuthenticated()]
        if self.request.user.role == 'GUIDE':
            return [IsAuthenticated(), IsGuide(), IsGuideOwner()]
        
        #Traveler Is not modify  Guide
        return [IsAuthenticated()]

    #Guide can see only own profile
    def get_queryset(self):
        user = self.request.user

        if user.role == 'ADMIN':
            return TravelGuide.objects.all()
        
        if user.role == 'GUIDE':
            return TravelGuide.objects.filter(account=user)
        #Traveler ==> view only
        return TravelGuide.objects.filter(availability=True)


#Traveler Viewset
class TravelerViewSet(viewsets.ModelViewSet):
    queryset = Traveler.objects.all()
    serializer_class = TravelerSerializer
    permission_classes = [IsAuthenticated]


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
