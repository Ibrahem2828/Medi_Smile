from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _
from django.core.validators import MinLengthValidator, RegexValidator


class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('patient', 'Patient'),
        ('doctor', 'Doctor'),
        ('supervisor', 'Supervisor'),
        ('admin', 'Admin'),
    )

    # تحقق من أن البريد الإلكتروني فريد
    email = models.EmailField(_('email address'), unique=True)

    # دور المستخدم
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='patient')

    # حالة الحساب
    is_active = models.BooleanField(default=True)

    # جنس المستخدم
    GENDER_CHOICES = [('male', 'Male'), ('female', 'Female')]
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, null=True, blank=True)

    # تاريخ ميلاد المستخدم
    birth_date = models.DateField(null=True, blank=True)

    # كلمة المرور يجب أن تكون مؤمنة
    password = models.CharField(
        max_length=128,
        validators=[
            MinLengthValidator(8),
            RegexValidator(
                regex=r'^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]+$',
                message="كلمة المرور يجب أن تحتوي على حرف كبير، حرف صغير، رقم ورمز خاص."
            )
        ]
    )

    # تغيير related_name لتجنب التعارض
    groups = models.ManyToManyField(
        'auth.Group',
        verbose_name=_('groups'),
        blank=True,
        related_name='customuser_groups'  # تغيير الاسم هنا
    )

    user_permissions = models.ManyToManyField(
        'auth.Permission',
        verbose_name=_('user permissions'),
        blank=True,
        related_name='customuser_user_permissions'  # تغيير الاسم هنا
    )

    def __str__(self):
        return self.username


class PatientInfo(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, primary_key=True)

    # الحالات الصحية المزمنة
    chronic_conditions = models.TextField(null=True, blank=True)

    # التحسس
    allergies = models.TextField(null=True, blank=True)

    # رقم الهاتف (مع التحقق من التنسيق)
    phone_regex = RegexValidator(
        regex=r'^\+?[0-9]{1,15}$',
        message="رقم الهاتف يجب أن يكون بصيغة +xxxxxxxxxxxxx."
    )
    phone = models.CharField(validators=[phone_regex], max_length=17, null=True, blank=True)

    # عنوان المريض
    address = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - Patient"


class DoctorInfo(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, primary_key=True)

    # التخصص
    specialization = models.CharField(max_length=100)

    # عدد سنوات الخبرة
    experience_years = models.PositiveIntegerField()

    # السيرة الذاتية
    bio = models.TextField()

    # الموقع الجغرافي
    location = models.TextField()

    # متوسط التقييمات
    rating_avg = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)

    # تكلفة الجلسة الواحدة
    price_per_session = models.DecimalField(max_digits=10, decimal_places=2)

    # صورة الملف الشخصي
    profile_picture = models.URLField(null=True, blank=True)

    # المشرف
    supervisor = models.ForeignKey(
        CustomUser,
        on_delete=models.SET_NULL,
        null=True,
        related_name='supervised_doctors',
        limit_choices_to={'role': 'supervisor'}
    )

    def __str__(self):
        return f"{self.user.username} - Doctor"


class SupervisorInfo(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, primary_key=True)

    # قسم العمل
    department = models.CharField(max_length=100)

    # اسم الكلية
    college_name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.user.username} - Supervisor"


class Diagnosis(models.Model):
    patient = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='diagnoses')

    # نص الأعراض
    symptoms_text = models.TextField()

    # نتيجة التحليل الذكي
    AI_RESULT_CHOICES = [
        ('needs_consultation', 'Needs Consultation'),
        ('not_needed', 'Not Needed')
    ]
    ai_result = models.CharField(max_length=20, choices=AI_RESULT_CHOICES)

    # تاريخ التشخيص
    diagnosis_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Diagnosis by {self.patient.username}"


class Appointment(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    )

    patient = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='appointments')
    doctor = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='received_appointments')

    # تاريخ ووقت الحجز
    appointment_date = models.DateTimeField()

    # حالة الجلسة
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    # تاريخ إنشاء الجلسة
    created_at = models.DateTimeField(auto_now_add=True)

    # ملخص التشخيص
    diagnosis_summary = models.TextField(null=True, blank=True)

    # حالة الأرشفة
    is_archived = models.BooleanField(default=False)

    def __str__(self):
        return f"Appointment with {self.doctor.username} for {self.patient.username}"


class MedicalNote(models.Model):
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE, related_name='notes')
    note = models.TextField()

    # المستخدم الذي أنشأ الملاحظة
    created_by = models.ForeignKey(CustomUser, on_delete=models.CASCADE)

    # تاريخ إنشاء الملاحظة
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Note for {self.appointment.patient.username}"


class MedicalProcedure(models.Model):
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE, related_name='procedures')

    # نوع الإجراء الطبي
    procedure_type = models.CharField(max_length=100)

    # وصف الإجراء الطبي
    description = models.TextField()

    # الطبيب الذي قام بالإجراء
    performed_by = models.ForeignKey(CustomUser, on_delete=models.CASCADE)

    def __str__(self):
        return f"Procedure for {self.appointment.patient.username}"


class DoctorRating(models.Model):
    patient = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='ratings')
    doctor = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='received_ratings')
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE, null=True, blank=True)

    # التقييم (من 1 إلى 5)
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])

    # التعليق
    comment = models.TextField(blank=True, null=True)

    # تاريخ إنشاء التقييم
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Rating for {self.doctor.username} by {self.patient.username}"


class ChatRoom(models.Model):
    patient = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='chat_rooms_patient')
    doctor = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='chat_rooms_doctor')

    def __str__(self):
        return f"Chat Room between {self.patient.username} and {self.doctor.username}"


class Message(models.Model):
    room = models.ForeignKey(ChatRoom, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    content = models.TextField()

    # تاريخ إرسال الرسالة
    sent_at = models.DateTimeField(auto_now_add=True)

    # حالة قراءة الرسالة
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"Message from {self.sender.username}"


class Notification(models.Model):
    recipient = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='notifications')

    # عنوان الإشعار
    title = models.CharField(max_length=255)

    # محتوى الإشعار
    body = models.TextField()

    # نوع الإشعار
    TYPE_CHOICES = [
        ('reminder', 'Reminder'),
        ('new_appointment', 'New Appointment'),
        ('rating', 'Rating'),
        ('supervisor_note', 'Supervisor Note'),
        ('system', 'System'),
    ]
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)

    # تاريخ إرسال الإشعار
    sent_at = models.DateTimeField(auto_now_add=True)

    # حالة قراءة الإشعار
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"Notification to {self.recipient.username}"