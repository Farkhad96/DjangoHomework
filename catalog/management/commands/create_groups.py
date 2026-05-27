from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Создает группу "Модератор продуктов" и назначает права'

    def handle(self, *args, **options):
        group, _ = Group.objects.get_or_create(name='Модератор продуктов')

        permissions = Permission.objects.filter(
            codename__in=['can_unpublish_product', 'delete_product'],
            content_type__app_label='catalog',
        )
        group.permissions.set(permissions)

        self.stdout.write(self.style.SUCCESS('Группа "Модератор продуктов" создана/обновлена'))
