# tasks/urls.py
from rest_framework.routers import DefaultRouter # [cite: 317]
from .views import TaskViewSet, CategoryViewSet

router = DefaultRouter() # [cite: 319]
router.register(r'tasks', TaskViewSet, basename='task') # [cite: 320-323]
router.register(r'categories', CategoryViewSet, basename='category')

urlpatterns = router.urls # [cite: 332]