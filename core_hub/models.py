from django.db import models
from django.conf import settings

class SiteSettings(models.Model):
    site_name = models.CharField(max_length=100, default='GlobalEdu Hub')
    contact_email = models.EmailField(blank=True)
    maintenance_mode = models.BooleanField(default=False)
    allowed_file_types = models.CharField(max_length=255, default='pdf,doc,docx,jpg,png,mp4')
    max_upload_size_mb = models.PositiveIntegerField(default=50)

    class Meta:
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return self.site_name

class AuditLog(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    action = models.CharField(max_length=255)
    model_name = models.CharField(max_length=100)
    object_id = models.PositiveIntegerField()
    changes = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.action} on {self.model_name}"

class FAQ(models.Model):
    question = models.CharField(max_length=255)
    answer = models.TextField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.question
