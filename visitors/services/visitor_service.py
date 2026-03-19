from visitors.models import Visitor
from django.utils import timezone


def create_visitor_entry(data, user):
    # Check if visitor already inside (duplicate prevention)
    exists = Visitor.objects.filter(
        phone=data["phone"],
        visiting_flat=data["visiting_flat"],
        exit_time__isnull=True
    ).exists()

    if exists:
        raise ValueError("Visitor already inside")

    # Create visitor entry
    visitor = Visitor.objects.create(
        name=data["name"],
        phone=data["phone"],
        visiting_flat=data["visiting_flat"],
        purpose=data.get("purpose", ""),
        entered_by=user
    )

    return visitor


def mark_visitor_exit(visitor_id):
    visitor = Visitor.objects.get(id=visitor_id)

    if visitor.exit_time:
        raise ValueError("Visitor already exited")

    visitor.exit_time = timezone.now()
    visitor.save()

    return visitor