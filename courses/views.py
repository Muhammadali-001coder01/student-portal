from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib import messages

from .models import Course
from .forms import CourseForm


@login_required
def course_list(request):
    courses = Course.objects.select_related('created_by').all()
    return render(request, 'courses/course_list.html', {'courses': courses})


@permission_required('courses.add_course', raise_exception=True)
def course_create(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save(commit=False)
            course.created_by = request.user
            course.save()
            messages.success(request, 'Kurs muvaffaqiyatli qo\'shildi!')
            return redirect('course_list')
    else:
        form = CourseForm()
    return render(request, 'courses/course_form.html', {'form': form, 'title': 'Yangi kurs qo\'shish'})