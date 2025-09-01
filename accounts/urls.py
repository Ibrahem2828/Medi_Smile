from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CustomUserViewSet, PatientInfoViewSet, DoctorInfoViewSet, SupervisorInfoViewSet, DiagnosisViewSet, AppointmentViewSet, MedicalNoteViewSet, MedicalProcedureViewSet, DoctorRatingViewSet, ChatRoomViewSet, MessageViewSet, NotificationViewSet

router = DefaultRouter()
router.register(r'customusers', CustomUserViewSet)
router.register(r'patientinfos', PatientInfoViewSet)
router.register(r'doctorinfos', DoctorInfoViewSet)
router.register(r'supervisorinfos', SupervisorInfoViewSet)
router.register(r'diagnoses', DiagnosisViewSet)
router.register(r'appointments', AppointmentViewSet)
router.register(r'medicalnotes', MedicalNoteViewSet)
router.register(r'medicalprocedures', MedicalProcedureViewSet)
router.register(r'doctorratings', DoctorRatingViewSet)
router.register(r'chatrooms', ChatRoomViewSet)
router.register(r'messages', MessageViewSet)
router.register(r'notifications', NotificationViewSet)

urlpatterns = [
    path('', include(router.urls)),
]