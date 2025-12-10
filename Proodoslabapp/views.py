from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import Project
from django.core.files.storage import FileSystemStorage


# READ — List all projects
def project_list(request):
    projects = Project.objects.all()
    
    return render(request, 'project_list.html', {'projects': projects})


# CREATE
def project_create(request):
    if request.method == 'POST':
        title = request.POST['title']
        description = request.POST['description']
        sector = request.POST['sector']
        team_members = request.POST['team_members']
        impact_score = request.POST['impact_score']

        image = None
        if 'image' in request.FILES:
            image = request.FILES['image']

        Project.objects.create(
            title=title,
            description=description,
            sector=sector,
            team_members=team_members,
            impact_score=impact_score,
            image=image
        )

        return redirect('project_list')

    return render(request, 'project_create.html')


# UPDATE
def project_update(request, pk):
    project = get_object_or_404(Project, pk=pk)

    if request.method == 'POST':
        project.title = request.POST['title']
        project.description = request.POST['description']
        project.sector = request.POST['sector']
        project.team_members = request.POST['team_members']
        project.impact_score = request.POST['impact_score']
        
        if 'image' in request.FILES:
            project.image = request.FILES['image']
            
        project.save()
        return redirect('project_list')

    return render(request, 'project_update.html', {'project': project})

# DELETE
def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)
    project.delete()
    return redirect('project_list')