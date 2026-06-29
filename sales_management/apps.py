from django.apps import AppConfig


class SalesManagementConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'sales_management'
    verbose_name = '🏷️ Sales Management'

    def ready(self):
        """Import signals when the app is ready"""
        try:
            import sales_management.signals  # noqa
        except ImportError:
            pass
