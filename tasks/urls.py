from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import register_user, TaskViewSet

router = DefaultRouter()
router.register('tasks', TaskViewSet, basename='task')

urlpatterns = [
    path('register/', register_user),

    # --------------------------- url for class based views --------------------------
    path('', include(router.urls)),

    # --------------------------- url for function based views --------------------------
    # path('tasks/', task_list),
    # path('tasks/<int:pk>/', task_detail),
]
