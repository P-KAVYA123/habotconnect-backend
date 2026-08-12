from rest_framework import generics
from rest_framework.response import Response
from rest_framework import status

from .models import LSAProfile, BookingRequest
from .serializers import LSAProfileSerializer, BookingRequestSerializer


class LSAListView(generics.ListAPIView):
    serializer_class = LSAProfileSerializer

    def get_queryset(self):
        queryset = LSAProfile.objects.filter(is_available=True)

        location = self.request.query_params.get("location")
        skill = self.request.query_params.get("skill")

        if location:
            queryset = queryset.filter(location__iexact=location)

        if skill:
            queryset = queryset.filter(skills__icontains=skill)

        return queryset.order_by("id")


class BookingCreateView(generics.CreateAPIView):
    serializer_class = BookingRequestSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        parent = serializer.validated_data["parent"]
        lsa = serializer.validated_data["lsa"]
        requested_date = serializer.validated_data["requested_date"]
        start_time = serializer.validated_data["start_time"]
        end_time = serializer.validated_data["end_time"]

        # Make sure the end time is after the start time
        if start_time >= end_time:
            return Response(
                {"error": "End time must be after start time."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Check for overlapping bookings for the same LSA
        overlapping_booking = BookingRequest.objects.filter(
            lsa=lsa,
            requested_date=requested_date,
            status__in=[
                BookingRequest.Status.PENDING,
                BookingRequest.Status.CONFIRMED,
            ],
            start_time__lt=end_time,
            end_time__gt=start_time,
        ).exists()

        if overlapping_booking:
            return Response(
                {"error": "LSA is already booked for this time."},
                status=status.HTTP_409_CONFLICT,
            )

        booking = serializer.save()

        return Response(
            BookingRequestSerializer(booking).data,
            status=status.HTTP_201_CREATED,
        )