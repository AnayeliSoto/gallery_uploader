from django.views.generic import CreateView, ListView, DetailView
from django.urls import reverse
from django.shortcuts import redirect
from .models import Image, Comment
from .forms import ImageForm, CommentForm

# Upload view
class ImageUploadView(CreateView):
    model = Image
    form_class = ImageForm
    template_name = 'gallery/upload.html'

    def form_valid(self, form):
        obj = form.save(commit=False)
        # Ensure session exists
        if not self.request.session.session_key:
            self.request.session.create()
        obj.uploader_session_key = self.request.session.session_key
        obj.save()
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('gallery:list')


# List view
class ImageListView(ListView):
    model = Image
    template_name = 'gallery/gallery_list.html'
    context_object_name = 'images'

    def get_queryset(self):
        queryset = Image.objects.all().order_by('-uploaded_at')
        tag = self.request.GET.get('tag')
        mine = self.request.GET.get('mine')
        if tag:
            queryset = queryset.filter(tags__icontains=tag)
        if mine:
            session_key = self.request.session.session_key
            if session_key:
                queryset = queryset.filter(uploader_session_key=session_key)
        return queryset


# Detail view with comments
class ImageDetailView(DetailView):
    model = Image
    template_name = 'gallery/image_detail.html'
    context_object_name = 'image'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comments'] = self.object.comments.all().order_by('-created_at')
        context['form'] = CommentForm()

        # Recently viewed images stored in session
        recently_viewed = self.request.session.get('recently_viewed', [])
        if self.object.id in recently_viewed:
            recently_viewed.remove(self.object.id)
        recently_viewed.insert(0, self.object.id)
        self.request.session['recently_viewed'] = recently_viewed[:5]  # keep last 5
        context['recently_viewed'] = Image.objects.filter(id__in=recently_viewed).order_by('-uploaded_at')

        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.image = self.object
            comment.save()
        return redirect('gallery:detail', pk=self.object.id)
