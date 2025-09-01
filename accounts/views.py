from rest_framework import viewsets
from accounts.models import CustomUser, PatientInfo, DoctorInfo, SupervisorInfo, Diagnosis, Appointment, MedicalNote, MedicalProcedure, DoctorRating, ChatRoom, Message, Notification
from accounts.serializers import CustomUserSerializer, PatientInfoSerializer, DoctorInfoSerializer, SupervisorInfoSerializer, DiagnosisSerializer, AppointmentSerializer, MedicalNoteSerializer, MedicalProcedureSerializer, DoctorRatingSerializer, ChatRoomSerializer, MessageSerializer, NotificationSerializer

class CustomUserViewSet(viewsets.ModelViewSet):
    queryset = CustomUser.objects.all()
    serializer_class = CustomUserSerializer

class PatientInfoViewSet(viewsets.ModelViewSet):
    queryset = PatientInfo.objects.all()
    serializer_class = PatientInfoSerializer

class DoctorInfoViewSet(viewsets.ModelViewSet):
    queryset = DoctorInfo.objects.all()
    serializer_class = DoctorInfoSerializer

class SupervisorInfoViewSet(viewsets.ModelViewSet):
    queryset = SupervisorInfo.objects.all()
    serializer_class = SupervisorInfoSerializer

class DiagnosisViewSet(viewsets.ModelViewSet):
    queryset = Diagnosis.objects.all()
    serializer_class = DiagnosisSerializer

class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer

class MedicalNoteViewSet(viewsets.ModelViewSet):
    queryset = MedicalNote.objects.all()
    serializer_class = MedicalNoteSerializer

class MedicalProcedureViewSet(viewsets.ModelViewSet):
    queryset = MedicalProcedure.objects.all()
    serializer_class = MedicalProcedureSerializer

class DoctorRatingViewSet(viewsets.ModelViewSet):
    queryset = DoctorRating.objects.all()
    serializer_class = DoctorRatingSerializer

class ChatRoomViewSet(viewsets.ModelViewSet):
    queryset = ChatRoom.objects.all()
    serializer_class = ChatRoomSerializer

class MessageViewSet(viewsets.ModelViewSet):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer

class NotificationViewSet(viewsets.ModelViewSet):
    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer