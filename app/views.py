from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse,JsonResponse
from app.models import course as cour
from django.views.decorators.csrf import csrf_exempt
# Create your views here.
@csrf_exempt
def courseview(request):
    if request.method == 'POST':
        title= request.POST['title']
        author=request.POST['author']
        description=request.POST['description']
        
        cour.objects.create(
            title=title,
            author=author,
            description=description,
        )
        return HttpResponse("Book added successfully ")
    return HttpResponse("Send a request with book details.")

def coursedel(request,course_id):
 if request.method == 'POST':
    data = get_object_or_404(cour, id=course_id)
    data.title=request.POST['title']
    data.author=request.POST['author']
    data.description=request.POST['description']
    data.save()
    # return redirect(courseview)
    return JsonResponse({"message": "Course updated successfully"})
    
 return JsonResponse({"error": "Invalid request"}, status=400)