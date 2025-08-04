from django.shortcuts import render
# photos/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Photo
from .forms import PhotoForm

# View for uploading a photo
def upload_photo(request):
    if request.method == 'POST':
        form = PhotoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('photo_list')
    else:
        form = PhotoForm()
    return render(request, 'photos/upload.html', {'form': form})

# View for listing all photos
def photo_list(request):
    photos = Photo.objects.all()
    return render(request, 'photos/list.html', {'photos': photos})

# View for updating a photo
def update_photo(request, id):  # Ensure `id` is a parameter here
    photo = get_object_or_404(Photo, id=id)
    if request.method == 'POST':
        form = PhotoForm(request.POST, request.FILES, instance=photo)
        if form.is_valid():
            form.save()
            return redirect('photo_list')  # Redirect after successful update
    else:
        form = PhotoForm(instance=photo)
    return render(request, 'photos/update.html', {'form': form})

# View for deleting a photo
def delete_photo(request, id):  # Ensure `id` is passed as a parameter
    photo = get_object_or_404(Photo, id=id)  # Get the photo by ID
    if request.method == 'POST':
        photo.delete()  # Delete the photo
        return redirect('photo_list')  # Redirect after deletion
    return render(request, 'photos/delete_confirm.html', {'photo': photo})

