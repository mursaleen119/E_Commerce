from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render
@login_required
@user_passes_test(lambda u: u.is_staff)
def admin_dashboard(request):
    return render(request, 'admin/dashboard.html')
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required, user_passes_test
from django.utils.decorators import method_decorator
from django.shortcuts import render
from django.contrib.auth.views import LoginView

class AdminLoginView(LoginView):
    template_name = 'registration/admin.login.html'
    success_url = reverse_lazy('admin:index')

    def get_success_url(self):
        return str(self.success_url)
    @method_decorator([login_required, user_passes_test(lambda u: u.is_staff)], name='dispatch')
    def admin_dashboard(request):
        return render(request, 'admin/dashboard.html')
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Admin Login'
        return context
    def form_valid(self, form):
        response = super().form_valid(form)
        if not self.request.user.is_staff:
            from django.contrib.auth import logout
            logout(self.request)
            form.add_error(None, 'You are not authorized as admin.')
            return self.form_invalid(form)
        return response
