from django.contrib import admin
from django.urls import path
from starlinker import views   # ✅ IMPORT FROM APP, NOT CONFIG

urlpatterns = [
    path('admin/', admin.site.urls),

    # HOME
    path('', views.home, name='home'),

    # MISSIONS
    path('missions/', views.missions, name='missions'),
    path('missions/<int:mission_id>/', views.mission_detail, name='mission_detail'),

    # AGENCIES
    path('agencies/', views.agencies_list, name='agencies_list'),

    # ISS TRACKER
    path('iss/', views.iss_tracker, name='iss_tracker'),

    # ASTRONAUTS
    path('astronauts/', views.astronauts, name='astronauts'),

    # SATELLITES (LIVE MAP ✅)
    path('satellites/', views.satellites_live, name='satellites_live'),

    # AI ASSISTANT
    path('ai/', views.ask_ai, name='ask_ai'),

    # AUTH
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # PROFILE
    path('profile/', views.profile_view, name='profile'),

    # FAVORITES
    path('my-missions/', views.my_missions, name='my_missions'),

    path('digital-twin/', views.digital_twin, name='digital_twin'),

]













