from rest_framework import serializers
from .models import *

class AcademicSerializer(serializers.ModelSerializer):
    class Meta:
        model = AcademicInformation
        exclude = ['student']

class CourseInterestSerializer(serializers.ModelSerializer):
    class Meta:
        model = CourseInterest
        exclude = ['student']

class FuturePlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = FuturePlan
        exclude = ['student']

    def validate(self, data):
        if data.get("going_abroad") and not data.get("preferred_country"):
            raise serializers.ValidationError(
                "Preferred country required if going abroad"
            )
        return data

class AdditionalSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdditionalInformation
        exclude = ['student']

class StudentSerializer(serializers.ModelSerializer):
    academic_information = AcademicSerializer()
    course_interest = CourseInterestSerializer()
    future_plan = FuturePlanSerializer()
    additional_information = AdditionalSerializer()

    class Meta:
        model = Student
        fields = '__all__'

    def create(self, validated_data):
        academic_data = validated_data.pop('academic_information')
        course_data = validated_data.pop('course_interest')
        future_data = validated_data.pop('future_plan')
        additional_data = validated_data.pop('additional_information')

        student = Student.objects.create(**validated_data)
        AcademicInformation.objects.create(student=student, **academic_data)
        CourseInterest.objects.create(student=student, **course_data)
        FuturePlan.objects.create(student=student, **future_data)
        AdditionalInformation.objects.create(student=student, **additional_data)

        return student