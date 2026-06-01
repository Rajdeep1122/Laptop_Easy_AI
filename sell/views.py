from django.shortcuts import render

from marketplace.models import Laptop



def sell_laptop(request):

    message = ""


    if request.method == "POST":

        Laptop.objects.create(

            title=request.POST["title"],

            price=request.POST["price"],

            description=request.POST["description"],

            condition=request.POST["condition"],

            seller_email=request.POST["seller_email"],

            image=request.FILES["image"],

            approved=False
        )


        message = (

            "Laptop submitted successfully. Waiting for admin approval."

        )


    return render(

        request,

        "sell.html",

        {

            "message": message

        }

    )