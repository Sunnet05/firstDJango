from django.shortcuts import render
from django.views.generic.edit import CreateView,UpdateView,DeleteView
from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, DetailView
from .models import Book
from django.db.models import Q
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
# Create your views here.
class bookCreateView( LoginRequiredMixin,UserPassesTestMixin, CreateView):
    model = Book
    template_name = 'bookCreate.html'
    fields = ['image','title', 'pages','authors', 'categories','languages', 'ranking']

    def test_func(self):
        return self.request.user.is_superuser

class bookListView(ListView):
    model = Book
    template_name = 'home.html'

    def get_queryset(self):
        queryset = super().get_queryset()
        q = self.request.GET.get('q', '').strip()
        min_rank = self.request.GET.get('min_rank', '')
        max_rank = self.request.GET.get('max_rank', '')
        language = self.request.GET.get('language', '')
        if q:
            for word in q.split():
                queryset = queryset.filter(
                    Q(title__icontains=word) |
                    Q(authors__icontains=word) |
                    Q(categories__icontains=word)
                )
        if min_rank:
            queryset = queryset.filter(ranking__gte=min_rank)
        if max_rank:
            queryset = queryset.filter(ranking__lte=max_rank)
        if language:
            queryset = queryset.filter(languages__icontains=language)
        return queryset.distinct()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['language'] = self.request.GET.get('language', '')
        context['min_rank'] = self.request.GET.get('min_rank', '')
        context['max_rank'] = self.request.GET.get('max_rank', '')
        context['q'] = self.request.GET.get('q', '').strip()
        return context

class bookDetailView(DetailView):
    model = Book
    template_name = 'bookDetail.html'

class bookUpdateView(LoginRequiredMixin, UserPassesTestMixin,  UpdateView):
    model = Book
    template_name = 'bookEdit.html'
    fields = ['image','title', 'pages', 'authors', 'categories', 'languages','ranking']

    def test_func(self):
        return self.request.user.is_superuser

class bookDeleteView(LoginRequiredMixin, UserPassesTestMixin,DeleteView):
    model = Book
    template_name = 'bookDelete.html'
    success_url = reverse_lazy('home')

    def test_func(self):
        return self.request.user.is_superuser