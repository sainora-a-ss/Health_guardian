from accounts.models import DoctorProfile

def update_default_photos():
    default_photo_path = "accounts/doctor_profile_photo/profile_photo_default.jpg"
    profiles_without_photo = DoctorProfile.objects.filter(photo="")  # Filter profiles with empty photo fields
    profiles_updated = 0

    for profile in profiles_without_photo:
        profile.photo = default_photo_path
        profile.save()
        profiles_updated += 1

    print(f"Successfully updated {profiles_updated} profiles to use the default photo.")
