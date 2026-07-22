from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Ad, Category, AdImage
from .forms import AdForm, AdImageForm

def ad_list(request):
    query = request.GET.get('q')
    ads = Ad.objects.all().order_by('-created_at')
    if query:
        ads = ads.filter(title__icontains=query)
    return render(request, 'ads/ad_list.html', {'ads': ads})

def ad_detail(request, pk):
    ad = get_object_or_404(Ad, pk=pk)
    return render(request, 'ads/ad_detail.html', {'ad': ad})

@login_required
def ad_create(request):
    if request.method == 'POST':
        form = AdForm(request.POST)
        if form.is_valid():
            ad = form.save(commit=False)
            ad.author = request.user
            ad.save()
            images = request.FILES.getlist('images')
            for img in images:
                AdImage.objects.create(ad=ad, image=img)
            messages.success(request, 'Объявление создано!')
            return redirect('ad_detail', pk=ad.pk)
    else:
        form = AdForm()
    return render(request, 'ads/ad_create.html', {'form': form})

@login_required
def ad_edit(request, pk):
    ad = get_object_or_404(Ad, pk=pk, author=request.user)
    if request.method == 'POST':
        form = AdForm(request.POST, instance=ad)
        if form.is_valid():
            form.save()
            messages.success(request, 'Объявление обновлено!')
            return redirect('ad_detail', pk=ad.pk)
    else:
        form = AdForm(instance=ad)
    return render(request, 'ads/ad_edit.html', {'form': form, 'ad': ad})

@login_required
def ad_delete(request, pk):
    ad = get_object_or_404(Ad, pk=pk, author=request.user)
    if request.method == 'POST':
        ad.delete()
        messages.success(request, 'Объявление удалено!')
        return redirect('ad_list')
    return render(request, 'ads/ad_confirm_delete.html', {'ad': ad})