from rest_framework import serializers
from accounts.models import CustomUser, PatientInfo, DoctorInfo, SupervisorInfo, Diagnosis, Appointment, MedicalNote, MedicalProcedure, DoctorRating, ChatRoom, Message, Notification

# نموذج CustomUser Serializer
class CustomUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = '__all__'
        read_only_fields = ['is_active', 'date_joined']

# نموذج PatientInfo Serializer
class PatientInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientInfo
        fields = '__all__'

# نموذج DoctorInfo Serializer
class DoctorInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorInfo
        fields = '__all__'

# نموذج SupervisorInfo Serializer
class SupervisorInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = SupervisorInfo
        fields = '__all__'

# نموذج Diagnosis Serializer
class DiagnosisSerializer(serializers.ModelSerializer):
    class Meta:
        model = Diagnosis
        fields = '__all__'

# نموذج Appointment Serializer
class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = '__all__'

# نموذج MedicalNote Serializer
class MedicalNoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalNote
        fields = '__all__'

# نموذج MedicalProcedure Serializer
class MedicalProcedureSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalProcedure
        fields = '__all__'

# نموذج DoctorRating Serializer
class DoctorRatingSerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorRating
        fields = '__all__'

# نموذج ChatRoom Serializer
class ChatRoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChatRoom
        fields = '__all__'

# نموذج Message Serializer
class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = '__all__'

# نموذج Notification Serializer
class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = '__all__'