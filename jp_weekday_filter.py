#!/usr/bin/env python
# -*- coding: utf-8 -*-
r"""weekday_filter --

"""
import holidays
from django.contrib import admin
from django.utils.translation import gettext_lazy as _


class JPWeekdayFilter(admin.SimpleListFilter):
    title = _("Weekday / Holiday")
    parameter_name = "weekday"

    LIST_JP_HOLIDAYS = holidays.Japan()

    LOOKUPS = [
        ("2", _("MON")),
        ("3", _("TUE")),
        ("4", _("WED")),
        ("5", _("THU")),
        ("6", _("FRI")),
        ("7", _("SAT")),
        ("1", _("SUN")),
        ("holiday", _("Holiday")),
    ]

    @classmethod
    def is_jp_holiday(cls, a_date):
        return a_date in cls.LIST_JP_HOLIDAYS

    def lookups(self, request, model_admin):
        self.date_field = getattr(model_admin, "weekday_filter_field", "date")
        return self.LOOKUPS

    def queryset(self, request, queryset):
        value = self.value()
        if not value:
            return queryset

        date_field = getattr(self, "date_field", "date")

        if value == "holiday":
            ids = []
            for obj in queryset:
                date = self._resolve_attr(obj, date_field)
                if date and JPWeekdayFilter.is_jp_holiday(date):
                    ids.append(obj.pk)
            return queryset.filter(pk__in=ids)

        return queryset.filter(**{f"{date_field}__week_day": value})

    def _resolve_attr(self, obj, field_path):
        for attr in field_path.split("__"):
            obj = getattr(obj, attr, None)
            if obj is None:
                return None
        return obj



# For Emacs
# Local Variables:
# coding: utf-8
# End:
# weekday_filter.py ends here
