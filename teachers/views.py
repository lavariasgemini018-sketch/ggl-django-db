from django.db.models import Q
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TeacherForm
from .models import Teacher


@login_required
def teacher_list(request):
    teachers = Teacher.objects.all().order_by("last_name", "first_name")
    query = request.GET.get("q", "").strip()
    subject_filter = request.GET.get("subject", "")
    if query:
        teachers = teachers.filter(
            Q(first_name__icontains=query)
            | Q(middle_name__icontains=query)
            | Q(last_name__icontains=query)
            | Q(teacher_id__icontains=query)
            | Q(email__icontains=query)
        )
    if subject_filter:
        teachers = teachers.filter(subject=subject_filter)
    result_count = teachers.count()
    subjects = Teacher.objects.order_by("subject").values_list("subject", flat=True).distinct()
    page = Paginator(teachers, 10).get_page(request.GET.get("page"))
    return render(request, "teachers/teacher_list.html", {
        "teachers": page,
        "subjects": subjects,
        "search_query": query,
        "subject_filter": subject_filter,
        "result_count": result_count,
        "total_teachers": Teacher.objects.count(),
        "total_subjects": subjects.count(),
    })


@login_required
def teacher_create(request):
    form = TeacherForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("teacher_list")
    return render(request, "teachers/teacher_form.html", {"form": form, "title": "Add Teacher"})


@login_required
def teacher_update(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    form = TeacherForm(request.POST or None, instance=teacher)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("teacher_list")
    return render(request, "teachers/teacher_form.html", {"form": form, "title": "Update Teacher"})


@login_required
def teacher_delete(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == "POST":
        teacher.delete()
        return redirect("teacher_list")
    return render(request, "teachers/teacher_confirm_delete.html", {"teacher": teacher})
