from django.contrib import admin
from website.models import contact

# Register your models here.
@admin.register(contact)
class contactAdmin(admin.ModelAdmin):
    date_hierarchy = 'created_date'
    list_display=('name','subject','email','created_date')
    list_filter = ('email',)
    search_fields = ['name','message']
