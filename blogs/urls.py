from django.urls import path
from .views import(
   index,
   create_blog,
   update_blog,
   delete_blog,
   about_blog,
   area_blog,
   create_area,
   delete_area,
   update_area,
   city_blog,
   create_city,
   city_update_blog,
   city_delete_blog,

)
urlpatterns = [
    path('',index),
    path('create/',create_blog),
    path('update/<int:id>/',update_blog),
    path('delete/<int:id>/',delete_blog),
    path('about/',about_blog),
    path('area/',area_blog),
    path('create_area/',create_area),
    path('delete_area/<int:id>/',delete_area),
    path('update_area/<int:id>/',update_area),
    path('create_city/',create_city),
    path('city/',city_blog),
    path('city_create/',create_city),
    path('city_update/<int:id>/',city_update_blog),
    path('city_delete/<int:id>/',city_delete_blog),

]