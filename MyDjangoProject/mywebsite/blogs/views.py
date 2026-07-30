from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound
from django.urls import reverse
#from django.template.loader import render_to_string
# Create your views here.

#Creating dictionary for all types of blogs
blog_names = {
    "python-intro": "Introduction to python",
    "django-basics": "Django basics blog post",
    "python-oops": "Python oops blog post",
    "regex": "Regular expression blog post",
    "tkinter": None
}

def homepage(request):
    return render(request, "blogs/index.html")
    #res_data = render_to_string("blogs/index.html")
    #return HttpResponse(res_data)

def blogposts(request):
    blog_list = list(blog_names.keys())

    return render(request, "blogs/allposts.html", {"blogs": blog_list})
    #for b in blog_list:
        # reverse() function allows us to create paths by refering to the name of paths of the url
        # To use reverse() function we have to import first
      #  blog_path = reverse("blog-post", args=[b])
       # list_items += f"<li><a href='{blog_path}'>{b.capitalize()}</a></li>"

    #res_data = f"<ul>{list_items}</ul>"
   # return HttpResponse(res_data)

def process_blog_name(blog):
    python-intro => ["Python", "intro"] ===> "python intro" => "Python Intro"
    blog_list = blog.split("-")
    return " ".join(blog_list)

def blog_post(request, blog):
    #using dictionary in place of if else for more dynamic
    #if blog == "python_intro":
     #   return HttpResponse("<h1>Python post</h1>")
    #elif blog == "django_basics":
     #   return HttpResponse("<h1>Django basics blog post.</h1>")
    #elif blog == "python_oops":
     #   return HttpResponse("<h1>Object Oriented Programming with Python</h1>")
    #else:
     #   return HttpResponseNotFound("<h1>Blog post not found</h1>")
    try:
        res = blog_names[blog]
        return render(request, "blogs/posts.html", {
            "blog_text": res, "blog_name": process_blog_name(blog)})
    except Exception:
        res = HttpResponseNotFound("<h1>Blog post not found!</h1>")


#def blog_post_by_number(request, blog):
 #   return HttpResponse(blog)