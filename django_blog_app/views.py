from django.shortcuts import render,get_object_or_404,redirect
from django_blog_app.models import Post,Category
from django_blog_app.forms import AdminLoginForm,PostForm
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils.text import slugify
from django.db.models import Q
from django.core.paginator import Paginator

# Create your views here.
def show_home_view(request):
    query=request.GET.get('q','')
    posts=Post.objects.all()
    categories=Category.objects.all()
    cat=request.GET.get('category')

    # filters first
    if query:
        posts=posts.filter(
            Q(ps_title__icontains=query) | Q(ps_content__icontains=query)
        )

    if cat:
        posts=posts.filter(ps_category__name=cat)

    # pagination for the results of filters
    paginator=Paginator(posts,6)
    page_no=request.GET.get('page',1)
    page_ob=paginator.get_page(page_no)

    return render(request,'django_blog_app/homepage.html',{'posts':posts,'categories':categories,'query':query, 'page_ob':page_ob, 'selected_category':cat})

def show_post_details_view(request,slug):
    post=get_object_or_404(Post,ps_slug=slug)
    post.ps_views+=1
    post.save()
    return render(request,'django_blog_app/post_details.html',{'post':post})

def admin_login(request):
    if request.user.is_authenticated:
        return redirect('Admin_Dashboard')
    
    form=AdminLoginForm()
    if request.method=='POST':
        form=AdminLoginForm(request.POST)
        if form.is_valid():
            username=form.cleaned_data['username']
            password=form.cleaned_data['password']
            user=authenticate(request,username=username,password=password)
            if user and user.is_staff:
                login(request,user)
                messages.success(request,f'welcome back, {user.username}')
                return redirect('Admin_Dashboard')
            else:
                messages.error(request,'invalid credentials or not an admin')
    return render(request,'django_blog_app/admin_login.html',{'form':form})

def admin_logout(request):
    logout(request)
    messages.info(request,'you have been logged out')
    return redirect('home')

@login_required(login_url='/admin-login/')
def admin_dashboard_view(request):
    posts=Post.objects.all()
    return render(request,'django_blog_app/adm_dashboard.html',{'posts':posts})

@login_required(login_url='/admin-login/')
def new_post_view(request):
    form=PostForm()
    if request.method=='POST':
        form=PostForm(request.POST, request.FILES)
        if form.is_valid():
            post=form.save(commit=False)
            if not post.ps_slug:
                post.ps_slug=slugify(post.ps_title)
            post.save()
            messages.success(request,f'Post "{post.ps_title}" published!')
            return redirect('Admin_Dashboard')
    return render(request,'django_blog_app/post_form.html',{'form':form,'action':'New Post'})

@login_required(login_url='/admin-login/')
def edit_post_view(request,pk):
    post=get_object_or_404(Post,pk=pk)
    form=PostForm(instance=post)
    if request.method=='POST':
        form=PostForm(request.POST,request.FILES,instance=post)
        if form.is_valid():
            edited_post=form.save(commit=False)
            edited_post.ps_slug=slugify(edited_post.ps_title)
            edited_post.save()
            messages.success(request,f'Post with title "{edited_post.ps_title}" has been updated!')
            return redirect('Admin_Dashboard')
        else:
            messages.error(request,f'invalid input... please check and try again!')
    return render(request,'django_blog_app/post_form.html',{'form':form,'action':'Edit Post'})

@login_required(login_url='/admin-login/')
def del_post_view(request,pk):
    post=get_object_or_404(Post,pk=pk)
    if request.method=='POST':
        post.delete()
        messages.success(request,'post deleted successfully')
        return redirect('Admin_Dashboard')
    return render(request,'django_blog_app/post_confirm_delete.html',{'post':post})