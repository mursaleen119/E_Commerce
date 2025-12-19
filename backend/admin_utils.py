from django.contrib.auth.decorators import user_passes_test
from django.utils.decorators import method_decorator

admin_required = user_passes_test(lambda u: u.is_staff)

def admin_only(view_class):
    return method_decorator(admin_required, name='dispatch')(view_class)
