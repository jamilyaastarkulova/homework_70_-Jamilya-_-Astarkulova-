from django.urls import path, include

from api.views import ArticleView, CommentView

urlpatterns = [
    path('articles/', ArticleView.as_view(), name='article-list'),
    path("articles/<int:pk>/", ArticleView.as_view(), name='article-view'),
    path('articles/<int:article_pk>/comments/', CommentView.as_view(), name='comment-list'),
    path("comments/<int:pk>/", CommentView.as_view(), name='comment-view'),
]