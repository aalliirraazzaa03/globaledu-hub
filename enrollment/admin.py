from django.contrib import admin
from .models import Enrollment, SubscriptionPlan, Payment

@admin.register(SubscriptionPlan)
class SubscriptionPlanAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'duration_days')

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'enrolled_at', 'status', 'progress_percent')
    list_filter = ('status', 'course')
    search_fields = ('student__username', 'course__title')

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('transaction_id', 'student', 'amount', 'status', 'created_at')
    list_filter = ('status', 'method')
    search_fields = ('transaction_id', 'student__username')
    readonly_fields = ('created_at',)
