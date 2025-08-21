from django.contrib import admin
from store.models import Contact, Product, NetworkNode
from django.urls import reverse
from django.utils.html import format_html
from django.contrib import messages
from django.utils.translation import ngettext


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_filter = ('country',)
    list_display = ('email', 'country', 'city')
    search_fields = ('email',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_filter = ('launch_date',)
    list_display = ('name', 'model')
    search_fields = ('name',)


@admin.register(NetworkNode)
class NetworkNodeAdmin(admin.ModelAdmin):
    list_filter = ('node_type', 'contacts__city')
    list_display = ('name', 'node_type', 'supplier_link', 'debt', 'get_city')
    search_fields = ('name',)
    actions = ['clear_debt']

    def supplier_link(self, obj):
        if obj.supplier:
            url = reverse('admin:store_networknode_change', args=[obj.supplier.id])
            return format_html('<a href="{}">{}</a>', url, obj.supplier.name)
        return "-"
    supplier_link.short_description = 'Поставщик'

    def get_city(self, obj):
        return obj.contacts.city

    get_city.short_description = 'Город'
    get_city.admin_order_field = 'contacts__city'

    @admin.action(description="Clear debt")
    def clear_debt(self, request, queryset):
        updated = queryset.update(debt=0)
        self.message_user(
            request,
            ngettext(
                "%d задолженность очищена.",
                "%d задолженностей были очищены.",
                updated,
            )
            % updated,
            messages.SUCCESS,
        )
