"""URL configuration for the PCMaxing project.

The JSON API is mounted at both:
  * /api/...           (used by the Vite dev server, which proxies /_/backend
                         to this server and strips the prefix)
  * /_/backend/api/... (the path the built SPA calls in production / when the
                         frontend is served directly by Django)

When the React build (frontend/dist) exists, Django also serves it: hashed
assets under /assets/, a few root files, and index.html as the SPA fallback.
"""

from django.contrib import admin
from django.urls import include, path, re_path
from django.views.generic import TemplateView
from django.views.static import serve

from .settings import FRONTEND_DIST

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("catalog.urls")),
    path("_/backend/api/", include("catalog.urls")),
]

# Serve the built React SPA locally (no separate static server needed).
if FRONTEND_DIST.exists():
    urlpatterns += [
        re_path(
            r"^assets/(?P<path>.*)$",
            serve,
            {"document_root": FRONTEND_DIST / "assets"},
        ),
        re_path(
            r"^(?P<path>favicon\.ico|manifest\.json|robots\.txt|logo192\.png|logo512\.png)$",
            serve,
            {"document_root": FRONTEND_DIST},
        ),
        # SPA fallback: anything not matched above (and not an API/admin route)
        # returns index.html so client-side routing works.
        re_path(
            r"^(?!api/|_/backend/|admin/|assets/).*$",
            TemplateView.as_view(template_name="index.html"),
        ),
    ]
