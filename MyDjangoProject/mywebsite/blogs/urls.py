from django.urls import path
from . import views

urlpatterns = [
    #Sequence matters here
    path("", views.homepage),
    path("allposts", views.blogposts),
    #path("allposts/<int:blog>", views.blog_post_by_number), #we used it for if we enter any integer then it will go through it. ex.127.0.0.1:8000/blogs/allposts/1
    #path("allposts/<str:blog>", views.blog_post), #it converts the input into string then show the result
    path("allposts/<slug:blog>", views.blog_post, name="blog-post") #Slug means it support Albhabet, Numbers and Hiphen
        # Using name argument, we can rename allposts to any name it will not affect the code
]