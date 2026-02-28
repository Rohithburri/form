from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import (
    Student,
    AcademicInformation,
    CourseInterest,
    FuturePlan,
    AdditionalInformation
)

# -------------------------------
# Inline Models (OneToOne)
# -------------------------------

class AcademicInformationInline(admin.StackedInline):
    model = AcademicInformation
    extra = 0
    can_delete = False


class CourseInterestInline(admin.StackedInline):
    model = CourseInterest
    extra = 0
    can_delete = False


class FuturePlanInline(admin.StackedInline):
    model = FuturePlan
    extra = 0
    can_delete = False


class AdditionalInformationInline(admin.StackedInline):
    model = AdditionalInformation
    extra = 0
    can_delete = False


# -------------------------------
# Main Student Admin
# -------------------------------

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "full_name",
        "email",
        "mobile_number",
    )

    search_fields = (
        "full_name",
        "email",
        "mobile_number",
    )

    inlines = [
        AcademicInformationInline,
        CourseInterestInline,
        FuturePlanInline,
        AdditionalInformationInline,
    ]


# -------------------------------
# Optional: Separate Registrations
# -------------------------------

@admin.register(AcademicInformation)
class AcademicInformationAdmin(admin.ModelAdmin):
    list_display = (
        "student",
        "college_code",
        "department_course",
        "academic_year",
        "year_of_study",
        "cgpa_percentage_range",
    )
    search_fields = ("student__full_name",)


@admin.register(CourseInterest)
class CourseInterestAdmin(admin.ModelAdmin):
    list_display = ("student",)
    search_fields = ("student__full_name",)


@admin.register(FuturePlan)
class FuturePlanAdmin(admin.ModelAdmin):
    list_display = (
        "student",
        "plan_after_graduation",
        "going_abroad",
        "preferred_country",
    )
    list_filter = ("going_abroad",)


@admin.register(AdditionalInformation)
class AdditionalInformationAdmin(admin.ModelAdmin):
    list_display = (
        "student",
        "internship_completed",
        "interested_in_internship",
        "have_certifications",
    )
    list_filter = (
        "internship_completed",
        "interested_in_internship",
        "have_certifications",
    )