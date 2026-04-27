from django.shortcuts import render
from .models import Standard, Division, Timetable, SiteSettings

def timetable_view(request):
    # Fetch global settings (create default if not exists)
    settings = SiteSettings.objects.first()
    if not settings:
        settings = SiteSettings.objects.create()

    active_standards = Standard.objects.filter(is_active=True).order_by('display_order')
    active_divisions = Division.objects.filter(is_active=True).order_by('display_order')
    
    # Structure data for the template
    # We want: 
    # timetable_data = [
    #   {
    #       'standard': <Standard>,
    #       'divisions': [<Division>, <Division>],
    #       'rows': [
    #           {
    #               'order': 1, 
    #               'cells': { <Division.id>: <Timetable>, ... }
    #           }, ...
    #       ]
    #   }, ...
    # ]

    timetable_data = []

    for standard in active_standards:
        # Get all active timetable entries for this standard
        entries = Timetable.objects.filter(
            standard=standard,
            division__is_active=True,
            subject__is_active=True,
            is_active=True
        ).select_related('division', 'subject', 'teacher')

        if not entries.exists():
            continue

        # Find all unique orders for this standard
        orders = sorted(list(set(entries.values_list('order', flat=True))))
        
        # We only want to show divisions that actually have data for this standard
        div_ids_with_data = set(entries.values_list('division_id', flat=True))
        standard_divisions = [div for div in active_divisions if div.id in div_ids_with_data]

        rows = []
        for order in orders:
            order_entries = entries.filter(order=order)
            cells = {entry.division.id: entry for entry in order_entries}
            rows.append({
                'order': order,
                'cells': cells
            })

        timetable_data.append({
            'standard': standard,
            'divisions': standard_divisions,
            'rows': rows
        })

    context = {
        'settings': settings,
        'timetable_data': timetable_data,
    }
    return render(request, 'timetable.html', context)
