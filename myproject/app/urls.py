from django.urls import path
from .views import login_view, signup_view, logout_view, dashboard, add_bike, edit_bike, delete_bike, add_sale, edit_sale, delete_sale

urlpatterns = [
    path('login/', login_view, name='login'),
    path('signup/', signup_view, name='signup'),
    path('logout/', logout_view, name='logout'),
    path('', dashboard, name='dashboard'),
    path('add-bike/', add_bike, name='add_bike'),
    path('edit-bike/<int:id>/', edit_bike, name='edit_bike'),
    path('delete-bike/<int:id>/', delete_bike, name='delete_bike'),
    path('add-sale/', add_sale, name='add_sale'),
    path('edit-sale/<int:id>/', edit_sale, name='edit_sale'),
    path('delete-sale/<int:id>/', delete_sale, name='delete_sale'),
]
