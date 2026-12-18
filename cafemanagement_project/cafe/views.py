from django.urls import reverse_lazy
from django.shortcuts import get_object_or_404
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import CafeForm, MenuItemForm
from .models import Cafe, MenuItem


class CafeListView(ListView):
    model = Cafe
    template_name = "cafe/cafe_list.html"
    context_object_name = "cafes"

    def get_queryset(self):
        return Cafe.objects.prefetch_related("menu_items")


class CafeCreateView(CreateView):
    model = Cafe
    form_class = CafeForm
    template_name = "cafe/cafe_form.html"
    success_url = reverse_lazy("cafe_list")


class CafeUpdateView(UpdateView):
    model = Cafe
    form_class = CafeForm
    template_name = "cafe/cafe_form.html"
    success_url = reverse_lazy("cafe_list")


class CafeDeleteView(DeleteView):
    model = Cafe
    template_name = "cafe/cafe_confirm_delete.html"
    success_url = reverse_lazy("cafe_list")


class MenuItemCreateView(CreateView):
    model = MenuItem
    form_class = MenuItemForm
    template_name = "cafe/menu_item_form.html"

    def form_valid(self, form):
        form.instance.cafe = get_object_or_404(Cafe, pk=self.kwargs["cafe_pk"])
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["cafe"] = get_object_or_404(Cafe, pk=self.kwargs["cafe_pk"])
        return context

    def get_success_url(self):
        return reverse_lazy("cafe_list")


class MenuItemUpdateView(UpdateView):
    model = MenuItem
    form_class = MenuItemForm
    template_name = "cafe/menu_item_form.html"
    success_url = reverse_lazy("cafe_list")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["cafe"] = self.object.cafe
        return context


class MenuItemDeleteView(DeleteView):
    model = MenuItem
    template_name = "cafe/menu_item_confirm_delete.html"
    success_url = reverse_lazy("cafe_list")
