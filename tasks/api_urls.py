from rest_framework import routers
from .api_views import ProjectViewSet, TaskViewSet, WorkUnitViewSet

router = routers.DefaultRouter()
router.register(r"projects", ProjectViewSet)
router.register(r"tasks", TaskViewSet)
router.register(r"work-units", WorkUnitViewSet)

urlpatterns = router.urls

