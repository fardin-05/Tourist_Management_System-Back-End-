from django.contrib import admin
from .models import TravelGuide, Traveler
@admin.register(TravelGuide)
class TravelGuideAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'gender',
        'nationality',
        'phone_number',
        'experience',
        'availability',
        'per_day_rate',
        'rating'
    )

    list_filter = (
        'gender',
        'nationality',
        'availability',
        'experience'
    )

    search_fields = (
        'name',
        'email',
        'phone_number',
        'state_covered'
    )

    readonly_fields = ('rating',)

    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'gender', 'age', 'nationality', 'photo')
        }),
        ('Contact Information', {
            'fields': ('email', 'phone_number', 'address')
        }),
        ('Professional Details', {
            'fields': (
                'spoken_language',
                'experience',
                'state_covered',
                'availability',
                'per_day_rate',
                'resume',
                'rating'
            )
        }),
        ('Account & Medical', {
            'fields': ('account', 'medical_history')
        }),
    )
@admin.register(Traveler)
class TravelerAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'gender',
        'nationality',
        'destination',
        'hotel_needed',
        'travel_guide'
    )

    list_filter = (
        'gender',
        'nationality',
        'hotel_needed',
        'destination'
    )

    search_fields = (
        'name',
        'email',
        'phone',
        'passport_number',
        'nid'
    )

    fieldsets = (
        ('Personal Information', {
            'fields': ('name', 'gender', 'dob', 'photo', 'nationality')
        }),
        ('Contact Information', {
            'fields': ('email', 'phone', 'address')
        }),
        ('Identification', {
            'fields': ('nid', 'passport_number', 'passport_url')
        }),
        ('Travel Details', {
            'fields': (
                'destination',
                'language_preferences',
                'hotel_needed',
                'travel_guide'
            )
        }),
        ('Emergency & Medical', {
            'fields': ('emergency_contact', 'medical_history')
        }),
    )
