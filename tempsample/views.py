from django.shortcuts import render
colleges={
    'svecw':"shri vishnu",
    'vit':"vishnu",
}
def home(request):
    return render(request,"project.html",
                  {
                      "clg":colleges,
                  })