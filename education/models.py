from django.db import models
from django.core.validators import RegexValidator
# Create your models here.
class Education(models.Model):
    category_choices =[
        ("General","General"),
        ("OBC","OBC"),
        ("SC","SC"),
        ("ST","ST"),
    ]

    phone_validator = RegexValidator(
    regex=r'^\d{10}$',
    message="Phone number must be exactly 10 digits.",
    )

    GENDER_CHOICES =[
        ("male","Male"),
        ("Female","Female"),
        ("other","Other"),
    ]

    name_validator=RegexValidator(
        regex=r'^[A-Za-z ]+$',
        message="Name must contain only letters and spaces.",
    )

    name = models.CharField(max_length=100,validators=[name_validator])
    phone = models.CharField(max_length=10,validators=[phone_validator])
    email = models.EmailField(unique=True)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=10,choices=GENDER_CHOICES)
    image= models.ImageField(upload_to='student_image/')
    category=models.CharField(max_length=20,choices=category_choices)
    address = models.TextField()


    def __str__(self):
        return self.name
