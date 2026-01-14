from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.conf import settings
from .models import TravelGuide, Traveler

class EmailTokenObtainPairSerializer(TokenObtainPairSerializer):
    username_field = 'email'


#Travel Guide Serializer
class TravelGuideSerializer(serializers.ModelSerializer):
    username = serializers.CharField(
        source='account.usernae',
        read_only=True 
    )
    user_role = serializers.CharField(
        source='account.username',
        read_only=True
    )
    class Meta:
        model = TravelGuide
        fields = [
             'id',
            'account',
            'username',
            'user_role',
            'name',
            'gender',
            'nationality',
            'age',
            'spoken_language',
            'photo',
            'address',
            'phone_number',
            'experience',
            'state_covered',
            'availability',
            'per_day_rate',
            'resume',
            'rating',
            'medical_history',

        ]
        read_only_fields = ['id', 'rating']

#Traveler Serializer
class TravelerSerializer(serializers.ModelSerializer):
    username = serializers.CharField(
        source='account.username',
        read_only=True
    )

    travel_guide_name = serializers.CharField(
        source='travel_guide.name',
        read_only=True
    )
    class Meta:
        model = Traveler
        fields = [
            'id',
            'account',
            'username',
            'name',
            'gender',
            'dob',
            'photo',
            'nationality',
            'phone',
            'address',
            'nid',
            'passport_number',
            'passport_url',
            'medical_history',
            'emergency_contact',
            'language_preferences',
            'hotel_needed',
            'destination',
            'travel_guide',
            'travel_guide_name',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


#Nested Serializer for Traveler with Travel Guide details
class TravelerMiniSerializer(serializers.ModelSerializer):
    class Meta:
        model=Traveler
        fields=['id','name','destination','hotel_needed']


class TraveleGuideDetailSerializer(serializers.ModelSerializer):
    Travelers=TravelerMiniSerializer(many=True, read_only=True)
    class Meta:
        model=TravelGuide
        fields='__all__'
        

