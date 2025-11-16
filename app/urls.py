from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    # DEFAULT
    path('admin/', admin.site.urls),
    
    path('api/v1/', include('authentication.urls')),
    path('api/v1/', include('genres.urls')),
    path('api/v1/', include('actors.urls')),
    path('api/v1/', include('movies.urls')),
    path('api/v1/', include('reviews.urls')),
    
    # path('genres/<int:pk>/', genre_detail_view, name='genre-detail-view'), # FunctionView não precisa de .as_view()
]
