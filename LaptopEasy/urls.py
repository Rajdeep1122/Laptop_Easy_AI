from django.contrib import admin
from django.urls import path

from marketplace.views import (
    home,
    details
)

from sell.views import (
    sell_laptop
)

from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [

    path(
        'admin/',
        admin.site.urls
    ),

    path(
        '',
        home
    ),

    path(
        'sell/',
        sell_laptop
    ),

    path(
        'details/<int:id>/',
        details
    ),

]


urlpatterns += static(

    settings.MEDIA_URL,

    document_root=settings.MEDIA_ROOT

)