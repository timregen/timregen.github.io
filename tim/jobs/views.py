from django.shortcuts import get_object_or_404, render

from .models import Job


def job_list(request):
    jobs = Job.objects.all().order_by("-posted_at")
    return render(request, "jobs/job_list.html", {"jobs": jobs})


def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    return render(request, "jobs/job_detail.html", {"job": job})
