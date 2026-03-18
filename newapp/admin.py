from django.contrib import admin
from .models import Member

class MemberAdmin(admin.ModelAdmin):
    list_display='id',"firstname","lastname",'username','email','std_code','contact','address','district','state','pincode',"country"

admin.site.register(Member,MemberAdmin)
