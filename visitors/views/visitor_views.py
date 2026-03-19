from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from core.permissions.role_permissions import IsGuard
from rest_framework.permissions import IsAuthenticated


from visitors.serializers.visitor_serializer import (
    VisitorCreateSerializer,
    VisitorSerializer
)
from visitors.services.visitor_service import (
    create_visitor_entry,
    mark_visitor_exit
)
from visitors.models import Visitor


class VisitorEntryView(APIView):

    permission_classes = [IsAuthenticated, IsGuard]

    def post(self, request):
        serializer = VisitorCreateSerializer(data=request.data)

        if serializer.is_valid():
            try:
                visitor = create_visitor_entry(request.data, request.user)

                return Response({
                    "id": visitor.id,
                    "name": visitor.name,
                    "flat": str(visitor.visiting_flat),
                    "entry_time": visitor.entry_time
                })
            except ValueError as e:
                return Response({"error": str(e)}, status=400)

        return Response(serializer.errors, status=400)


class VisitorExitView(APIView):

    permission_classes = [IsAuthenticated, IsGuard]

    def post(self, request, visitor_id):
        try:
            visitor = mark_visitor_exit(visitor_id)

            return Response({
                "id": visitor.id,
                "exit_time": visitor.exit_time
            })
        
        except Visitor.DoesNotExist:
            return Response({"error": "Visitor not found"}, status=404)
        
        except Exception as e:
            return Response({"error": str(e)}, status=400)


class ActiveVisitorsView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        visitors = Visitor.objects.filter(exit_time__isnull=True)
        return Response(VisitorSerializer(visitors, many=True).data)