from django.shortcuts import render , redirect,get_object_or_404
from .models import *
from .forms import *
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login,logout

# Create your views here.
def index(request):
    return render(request,'index.html')

def tweet_list(request):
    tweets = Tweet.objects.all().order_by('-created_at')
    return render(request,'tweet_list.html',{"tweets":tweets})

@login_required
def tweet_create(request):
    if request.method == "POST":
        form = TweetForm(request.POST , request.FILES)
        if form.is_valid():
            tweet = form.save(commit= False) #commit false means data ko avi database mai  save nhi krna chata usse bash save kr rkhna h 
            tweet.user = request.user
            tweet.save()
            return redirect('tweet_list')
    else:
        form = TweetForm() # jb user ko empty form dete h

    return render(request,"tweet_form.html",{"form":form})

@login_required
def tweet_edit(request,tweet_id):
    tweet = get_object_or_404(Tweet,pk =tweet_id,user= request.user)
    if request.method == "POST":
        form = TweetForm(request.POST , request.FILES,instance=tweet)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user = request.user
            tweet.save()
            return redirect('tweet_list')
    else:
        form = TweetForm(instance=tweet)
    return render(request,"tweet_form.html",{"form":form})

@login_required
def tweet_delete(request,tweet_id):
    tweet = get_object_or_404(Tweet,pk = tweet_id,user = request.user)
    if request.method == 'POST':
        tweet.delete()
        return redirect('tweet_list')
    return render(request,'tweet_confirm_delete.html',{'tweet':tweet})

def register(request):
    if request.method == 'POST':
       form = UserRegistrationForm(request.POST)
       if form.is_valid():
           user = form.save(commit=False)
           user.set_password(form.cleaned_data['password1']) # data clean 
           user.save()
           login(request,user)
           return redirect('tweet_list')

    else:
        form = UserRegistrationForm()

    return render(request,'registration/register.html',{'form':form})

def user_logout(request):
    logout(request)
    return redirect("home")




