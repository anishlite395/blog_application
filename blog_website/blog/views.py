from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from blog.forms import PostForm


# Create your views here.
@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)

        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user

            #Determine action
            if 'save_draft' in request.POST:
                post.status = 'draft'
            elif 'publish' in request.POST:
                post.status = 'published'

            post.save()
            form.save_m2m()

            return redirect('create_post')
    else:
        form = PostForm()

    return render(request,'create_post.html', {'form':form})
