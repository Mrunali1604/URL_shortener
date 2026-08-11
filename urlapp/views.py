from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .utils import encode_base62
from .models import LinkInfo, ClickAnalytics
from django.http import HttpResponse
from django.http import JsonResponse
from .forms import RegisterForm
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from django.core.cache import cache
from django.contrib.auth import logout


# Create your views here.
def index(request):
    return render(request, 'index.html', {})

@login_required
def add(request): 
    if request.method == 'POST':
        link = request.POST['link']
        new_link = LinkInfo(user=request.user,link=link)
        new_link.save()          # Database assigns id

        new_link.link_id = encode_base62(new_link.id)
        new_link.save()          # Save the Base62 code

        return HttpResponse(new_link.link_id)
def shorten(request, short_code):

    
    cached_data = cache.get(short_code)

    if cached_data is None:
        link = get_object_or_404(LinkInfo, link_id=short_code)

        cached_data = {
            "url": link.link,
            "link_id": link.id
        }

        cache.set(short_code, cached_data, 3600)

    original_url = cached_data["url"]
    link_id = cached_data["link_id"]

    ClickAnalytics.objects.create(
        link_id=link_id,
        ip_address=request.META.get("REMOTE_ADDR"),
        user_agent=request.META.get("HTTP_USER_AGENT")
    )


    return redirect(original_url)

def stats(request, short_code):
    obj = LinkInfo.objects.get(link_id=short_code)

    recent_clicks = ClickAnalytics.objects.filter(
        link=obj
    ).order_by("-timestamp")[:5]

    clicks = []

    for click in recent_clicks:
        clicks.append({
            "timestamp": click.timestamp,
            "ip_address": click.ip_address,
            "user_agent": click.user_agent,
        })

    data = {
        "original_url": obj.link,
        "short_code": obj.link_id,
        "created_at": obj.created_at,
        "last_accessed": obj.last_accessed,
        "click_count": obj.click_count,
        "recent_clicks": clicks,
    }

    return JsonResponse(data)

@login_required
def dashboard(request, short_code):

    obj = LinkInfo.objects.get(
        link_id=short_code,
        user=request.user
    )

    recent_clicks = ClickAnalytics.objects.filter(
        link=obj
    ).order_by("-timestamp")[:10]

    total_clicks = ClickAnalytics.objects.filter(
        link=obj
    ).count()

    last_click = ClickAnalytics.objects.filter(
        link=obj
    ).order_by("-timestamp").first()

    context = {
        "link": obj,
        "recent_clicks": recent_clicks,
        "total_clicks": total_clicks,
        "last_click": last_click,
    }

    return render(request, "dashboard.html", context)

def register(request):

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")

    else:
        form = RegisterForm()

    return render(request, "register.html", {"form": form})


@login_required
def my_urls(request):

    urls = LinkInfo.objects.filter(
        user=request.user
    ).order_by("-created_at")

    return render(
        request,
        "my_urls.html",
        {"urls": urls}
    )

@login_required
def delete_url(request, short_code):
    obj = LinkInfo.objects.get(
        link_id=short_code,
        user=request.user
    )

    obj.delete()

    return redirect("my_urls")




@login_required
def update_link(request, short_code):

    link = LinkInfo.objects.get(
        link_id=short_code,
        user=request.user
    )

    if request.method == "POST":
        new_url = request.POST["link"]

        link.link = new_url
        link.save()

        # Remove stale Redis data
        cache.delete(short_code)

        return redirect("dashboard", short_code=short_code)

    return render(
        request,
        "update_link.html",
        {"link": link}
    )

def logout_view(request):
    logout(request)
    return redirect("index")