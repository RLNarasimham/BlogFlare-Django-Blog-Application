from django.urls import path
from django_blog_app import views

urlpatterns = [
    # public pages-no login needed
    path('',views.show_home_view,name='home_root'),
    path('home/',views.show_home_view,name='home'),
    path('post/<slug:slug>/',views.show_post_details_view,name='Post_Details'),
    
    # admin authentication
    path('admin-login/',views.admin_login,name='Admin_Login'),
    path('admin-logout/',views.admin_logout,name='Admin_Logout'),

    #urls that require admin login (admin dashboard)
    path('adm_dashboard/',views.admin_dashboard_view,name='Admin_Dashboard'),
    path('adm_dashboard/new/',views.new_post_view,name='New_Post'),
    path('adm_dashboard/edit/<int:pk>/',views.edit_post_view,name='Edit_Post'),
    path('adm_dashboard/delete/<int:pk>/',views.del_post_view,name='Delete_Post')
]