from django.urls import path
from visitors.views.visitor_views import (
    VisitorEntryView,
    VisitorExitView,
    ActiveVisitorsView
)

urlpatterns = [
    path("entry/", VisitorEntryView.as_view()),
    path("<int:visitor_id>/exit/", VisitorExitView.as_view()),
    path("active/", ActiveVisitorsView.as_view()),
]