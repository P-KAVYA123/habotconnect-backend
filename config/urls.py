from django.contrib import admin
from django.urls import path

from bookings.views import LSAListView, BookingCreateView


urlpatterns = [
    path("admin/", admin.site.urls),

    path(
        "api/lsas/",
        LSAListView.as_view(),
        name="lsa-list",
    ),

    path(
        "api/bookings/",
        BookingCreateView.as_view(),
        name="booking-create",
    ),
]