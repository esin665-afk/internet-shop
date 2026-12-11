from django.core.mail import send_mail
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import BlogPost


class BlogPostListView(ListView):
    """Список статей (только опубликованные)."""
    model = BlogPost
    template_name = 'blog/blogpost_list.html'
    context_object_name = 'posts'

    def get_queryset(self):
        # Задание: выводить только статьи с положительным признаком публикации
        return BlogPost.objects.filter(is_published=True)


class BlogPostDetailView(DetailView):
    """Детальная страница статьи (с увеличением счетчика просмотров)."""
    model = BlogPost
    template_name = 'blog/blogpost_detail.html'
    context_object_name = 'post'

    def get_object(self, queryset=None):
        # Задание: при открытии статьи увеличивать счетчик просмотров
        obj = super().get_object(queryset)
        obj.views_count += 1
        obj.save()

        # ДОПОЛНИТЕЛЬНОЕ ЗАДАНИЕ: проверяем, достигла ли статья 100 просмотров
        if obj.views_count == 100:
            send_mail(
                subject='Поздравляем! Статья набрала 100 просмотров!',
                message=f'Ура! Ваша статья "{obj.title}" достигла 100 просмотров.',
                from_email='noreply@myshop.ru',
                recipient_list=['esin665@mail.ru'],
                fail_silently=False,
            )

        return obj


class BlogPostCreateView(CreateView):
    """Создание новой статьи."""
    model = BlogPost
    fields = ['title', 'content', 'preview', 'is_published']
    template_name = 'blog/blogpost_form.html'
    success_url = reverse_lazy('blog:blogpost_list')


class BlogPostUpdateView(UpdateView):
    """Редактирование статьи."""
    model = BlogPost
    fields = ['title', 'content', 'preview', 'is_published']
    template_name = 'blog/blogpost_form.html'

    def get_success_url(self):
        # Задание: после редактирования перенаправить на страницу этой же статьи
        return reverse_lazy('blog:blogpost_detail', kwargs={'pk': self.object.pk})


class BlogPostDeleteView(DeleteView):
    """Удаление статьи."""
    model = BlogPost
    template_name = 'blog/blogpost_confirm_delete.html'
    success_url = reverse_lazy('blog:blogpost_list')
