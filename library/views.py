from django.shortcuts import render
from django.views.generic.edit import CreateView,UpdateView,DeleteView
from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, DetailView
from .models import Book
from django.db.models import Q




# Create your views here.
class bookCreateView(CreateView):
    model = Book
    template_name = 'bookCreate.html'
    fields = ['image','title', 'pages','authors', 'categories','languages', 'ranking']

class bookListView(ListView):
    model = Book
    template_name = 'home.html'

    def get_queryset(self):
        queryset = super().get_queryset()
        q = self.request.GET.get('q', '').strip()
        if q:
            queryset = queryset.filter(
                Q(title__icontains=q)
            ).distinct()
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['q'] = self.request.GET.get('q', '').strip()
        return context

class bookDetailView(DetailView):
    model = Book
    template_name = 'bookDetail.html'

class bookUpdateView(UpdateView):
    model = Book
    template_name = 'bookEdit.html'
    fields = ['image','title', 'pages', 'authors', 'categories', 'languages','ranking']

class bookDeleteView(DeleteView):
    model = Book
    template_name = 'bookDelete.html'
    success_url = reverse_lazy('home')

