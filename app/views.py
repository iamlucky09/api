from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse,JsonResponse
from app.models import Course as Cour
from django.views.decorators.csrf import csrf_exempt
# Create your views here.
@csrf_exempt
def courseview(request):
    if request.method == 'POST':
        title= request.POST.get('title')
        author=request.POST.get('author')
        description=request.POST.get('description')

        if not title or not author or not description:
            return HttpResponse("All fields are required.", status=400)
            
        print("Title:", title)
        Cour.objects.create(
            title=title,
            author=author,
            description=description,
        )
        return HttpResponse("Book added successfully ")
    return HttpResponse("Send a request with book details.")

# show page view
@csrf_exempt
def showpage(request):
    # select * from tablename
    # for fetching all the data from the table 
    all = Cour.objects.all()
    data=list(all.values())
    return JsonResponse(data,safe=False)


@csrf_exempt
def coursedel(request,course_id):
 if request.method == 'POST':
    data = get_object_or_404(Cour, id=course_id)

    data.title=request.POST['title']
    data.author=request.POST['author']
    data.description=request.POST['description']
    data.save()
    # return redirect(courseview)
    return JsonResponse({"message": "Course updated successfully"})
    
 return JsonResponse({"error": "Invalid request"}, status=400)

# delete data 
@csrf_exempt
def deleteda(request,course_id):
    deldata=Cour.objects.get(id=course_id)
    #query for delete
    deldata.delete()
    
    return JsonResponse({"message": "Course delete successfully"})
