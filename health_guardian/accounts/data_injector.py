from django.contrib.auth.models import User, Group
from accounts.models import DoctorProfile, SPECIALIZATIONS
from doctor.models import ClinicDetails, ClinicAppointmnetTimings, OnlineConsultationTimings
from faker import Faker
from random import sample
from datetime import time


# Define the number of doctors to add for each specialization
num_doctors_per_specialization = 5

# Initialize Faker to generate random names
fake = Faker()

# List to store generated first names
used_first_names = []

# Weekdays
WEEK = [
    ('monday', 'Monday'),
    ('tuesday', 'Tuesday'),
    ('wednesday', 'Wednesday'),
    ('thursday', 'Thursday'),
    ('friday', 'Friday'),
    ('saturday', 'Saturday'),
    ('sunday', 'Sunday')
]

# List of Kerala districts
KERALA_DISTRICTS = [
    'Alappuzha', 'Ernakulam', 'Idukki', 'Kannur', 'Kasaragod',
    'Kollam', 'Kottayam', 'Kozhikode', 'Malappuram', 'Palakkad',
    'Pathanamthitta', 'Thiruvananthapuram', 'Thrissur', 'Wayanad'
]

def data_injector_func():
    # Iterate over each specialization
    for specialization_key, specialization_value in SPECIALIZATIONS:
        for i in range(num_doctors_per_specialization):
            # Generate a unique first name
            while True:
                first_name = fake.first_name()
                if first_name not in used_first_names:
                    used_first_names.append(first_name)
                    break

            last_name = fake.last_name()

            # Generate a unique username
            username = f"{first_name.lower()}@doctor"
            counter = 1
            original_username = username
            while User.objects.filter(username=username).exists():
                username = f"{original_username}{counter}"
                counter += 1

            # Create User
            email = f"healthguardiantest@gmail.com"
            password = "Password@123"
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name
            )

            # Add User to Doctor Group
            group, created = Group.objects.get_or_create(name='doctor')
            group.user_set.add(user)

            # Create DoctorProfile
            experience = (i * 2) + 1
            doctor_profile = DoctorProfile.objects.create(
                user=user,
                specialization=specialization_value,
                experiance=experience,
                admin_approved=True
            )
            

            # Create ClinicDetails
            clinic_name = f"{first_name}'s Clinic"
            consultation_fee = 100
            state = "Kerala"
            district = KERALA_DISTRICTS[i % len(KERALA_DISTRICTS)]  # Cycle through districts
            ClinicDetails.objects.create(
                doctor=doctor_profile,
                clinic_name=clinic_name,
                consultation_fee=consultation_fee,
                state=state,
                district=district
            )

            # Create ClinicAppointmentTimings
            for day, weekday in WEEK:
                if day not in ['saturday', 'sunday']:  # Weekdays
                    ClinicAppointmnetTimings.objects.create(
                        doctor=doctor_profile,
                        day=day,
                        start_time=time(9, 0),
                        end_time=time(16, 0)
                    )
                else:  # Weekends
                    ClinicAppointmnetTimings.objects.create(
                        doctor=doctor_profile,
                        day=day,
                        start_time=None,
                        end_time=None
                    )

            # Create OnlineConsultationTimings
            for day, weekday in WEEK:
                if day not in ['saturday', 'sunday']:  # Weekdays
                    OnlineConsultationTimings.objects.create(
                        doctor=doctor_profile,
                        day=day,
                        start_time=time(16, 0),
                        end_time=time(21, 0)
                    )
                else:  # Weekends
                    OnlineConsultationTimings.objects.create(
                        doctor=doctor_profile,
                        day=day,
                        start_time=None,
                        end_time=None
                    )

    print("Done")

data_injector_func()