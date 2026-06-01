from django.shortcuts import render

from .models import Laptop



def home(request):

    search = request.GET.get(
        "search",
        ""
    )

    sort = request.GET.get(
        "sort",
        ""
    )


    laptops = Laptop.objects.filter(
        approved=True
    )


    if search:

        laptops = laptops.filter(
            title__icontains=search
        )


    if sort == "low":

        laptops = laptops.order_by(
            "price"
        )


    elif sort == "high":

        laptops = laptops.order_by(
            "-price"
        )


    return render(

        request,

        "home.html",

        {

            "laptops": laptops,

            "search": search,

            "sort": sort

        }

    )




def details(
    request,
    id
):

    laptop = Laptop.objects.get(
        id=id
    )

    return render(

        request,

        "details.html",

        {

            "laptop": laptop

        }

    )