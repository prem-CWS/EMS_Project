from django.shortcuts import render,redirect
from .models import Post

# Create your views here.
def home(request):
    posts=Post.objects.all()
    return render(request,'home.html',{'posts':posts})

def add_post(request):
    if request.method=="POST":
        title=request.POST['title']
        content=request.POST['content']
        author=request.POST['author']

        Post.objects.create(title=title,content=content,author=author)
        return redirect('/')
    return render(request,'add.html')

def delete_post(request,id):
    post=Post.objects.get(id=id)
    post.delete()
    return redirect('/')
