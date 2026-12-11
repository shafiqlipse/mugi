from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from accounts.models import *
from school.models import *
from support.models import *
from training.models import *


class UserAdmin(BaseUserAdmin):
    list_display = ("username", "email", "is_active", "is_school", "is_staff", "is_admin", "is_tech", "is_accounts", "school")  # Columns to display
    search_fields = ("username", "email", "school__name")  # Enables search
    list_filter = ("is_active", "is_school", "is_staff", "is_admin", "is_tech", "is_accounts")  # Enables filtering

class AthleteAdmin(admin.ModelAdmin):  # Inherit from admin.ModelAdmin
    list_display = ("fname", "lname", "index_number", "gender", "classroom", "school", "date_of_birth")
    search_fields = ("fname", "lname", "index_number", "school__name")  # Use school__name instead of school
    list_filter = ("classroom", "gender")
# Register your models here.
admin.site.register(Athlete, AthleteAdmin) 

class school_officialAdmin(admin.ModelAdmin):  # Inherit from admin.ModelAdmin
    list_display = ("fname", "lname", "nin", "role", "email", "school")
    search_fields = ("fname", "lname", "email", "school__name")  # Use school__name instead of school
    list_filter = ("role", "gender")
# Register your models here.
admin.site.register(school_official, school_officialAdmin) 

class SchoolAdmin(admin.ModelAdmin):  # Inherit from admin.ModelAdmin
    list_display = ("name", "center_number", "emis_number", "district")
    search_fields =( "name", "center_number", "emis_number")  # Use school__name instead of school

class TraineeAdmin(admin.ModelAdmin):  # Inherit from admin.ModelAdmin
    list_display = ("first_name", "last_name", "course", "venue", "gender","status")
    search_fields =("first_name", "last_name" )  # Use school__name instead of school
    list_filter = ("venue", "course")



# Register your models here.
admin.site.register(School, SchoolAdmin) 
admin.site.register(User, UserAdmin)
admin.site.register(Sport)
admin.site.register(Championship)
admin.site.register(Region)
admin.site.register(District)


# admin.site.register(City)
admin.site.register(Zone)
admin.site.register(Classroom)
admin.site.register(Respondent)

#hg dgfhyh dfyduf  yyfy u yfifgysdu sdgyyd
admin.site.register(Season)
admin.site.register(Course)
admin.site.register(Level)
admin.site.register(Venue)
admin.site.register(Trainee,TraineeAdmin)