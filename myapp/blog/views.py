from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.urls import reverse
from .models import Post,Contact,AboutUs
from django.http import Http404
from .forms import ContactForm




# Create your views here.

#static demo data
# posts = [
#     {'id':1,'title':'post 1','content':'content of post 1'},
#     {'id':2,'title':'post 2','content':'content of post 2'},
#     {'id':3,'title':'post 3','content':'content of post 3'},
#     {'id':4,'title':'post 4','content':'content of post 4'},
#     {'id':5,'title':'post 5','content':'content of post 5'},
#     {'id':6,'title':'post 6','content':'content of post 6'},
    
# ]

def index(request):
    blog_title = "Latest Blog"
    #getting data from post model
    posts = Post.objects.all() #Object Relational Mapping(ORM)

    #return HttpResponse("Hello world, this is my first blog app")
    return render(request,'blog/index.html',{'blog_title':blog_title,'posts':posts})


def detail(request,post_id):
    #post = next((item for item in posts if item['id'] == int(post_id)),None)
    #getting data from post model
    try:
        post = Post.objects.get(pk=post_id)
    except Post.DoesNotExist:
        raise Http404("Post Does Not Exist")
    
    #return HttpResponse(f"This is the detail page of my blog app for post {post_id}")
    return render(request,'blog/detail.html',{'post':post})

def old_url_view(request):
    return redirect(reverse('blog:new_url_view'))

def new_url_view(request):
    return HttpResponse("This is the new URL page")

def contact(request):
    if request.method =='POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            #Manually save to DB
            Contact.objects.create(
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                message=form.cleaned_data['message']
            )
            success_message = 'Your message has been saved in the database!'
            return render(request,'blog/contact.html',{
                'form': ContactForm(), #reset form
                'success_message':success_message,


            })
    else:
        form = ContactForm()
    return render(request,'blog/contact.html',{'form':form})

def about(request):
    about_content = AboutUs.objects.first()
    if about_content is None or not about_content.content:
        about_content = "Default content goes here." #Replace with your desired default string
    else:
        about_content = about_content.content
    return render(request,'blog/about.html',{'about_content':about_content})




