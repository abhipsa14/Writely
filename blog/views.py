from django.shortcuts import render
from django.http import HttpResponse

posts=[
    {
        'author':'Abhipsa',
        'title':'Blog Post 1',
        'content':'First post content',
        'date_posted':'June 1, 2024'
    },
    {
        'author':'John Doe',
        'content':'Second post content',
        'date_posted':'June 2, 2024'
    },
    {
        'author':'Jane Smith',
        'title':'Blog Post 3',
        'content':'Third post content',
        'date_posted':'June 3, 2024'
    }
]
def home(request):
    context={
        'posts':posts
    }
    return render(request,'blog/home.html',context)

def about(request):
    return render(request,'blog/about.html',{'title':'About'})