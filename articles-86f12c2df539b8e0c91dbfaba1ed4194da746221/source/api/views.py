import json
from http import HTTPStatus

from django.http import JsonResponse
from django.shortcuts import render
from django.views import View
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response


from api.serializers import ArticleSerializer, CommentSerializer
from webapp.models import Article, Comment


class ArticleView(APIView):
    def get(self, request, pk=None, *args, **kwargs):
        if pk is not None:
            article = get_object_or_404(Article, pk=pk)
            serializer = ArticleSerializer(article)
            return Response(serializer.data, status=HTTPStatus.OK)
        articles = Article.objects.all()
        serializer = ArticleSerializer(articles, many=True)
        return Response(serializer.data, status=HTTPStatus.OK)

    def post(self, request, *args, **kwargs):
        serializer = ArticleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(author_id=1)
            return Response(serializer.data)
        else:
            return Response(serializer.errors, status=HTTPStatus.BAD_REQUEST)

    def put(self, request, pk, *args, **kwargs):
        article = get_object_or_404(Article, pk=pk)
        data = {
            "title": request.data.get("title", article.title),
            "content": request.data.get("content", article.content),
        }
        serializer = ArticleSerializer(article, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=HTTPStatus.OK)
        return Response(serializer.errors, status=HTTPStatus.BAD_REQUEST)

    def delete(self, request, pk, *args, **kwargs):
        article = get_object_or_404(Article, pk=pk)
        article_pk = article.pk
        article.delete()
        return Response({"pk": article_pk}, status=HTTPStatus.NO_CONTENT)

class CommentView(APIView):
    def get(self, request, article_pk=None, comment_pk=None, *args, **kwargs):
        if comment_pk is not None:
            comment = get_object_or_404(Comment, pk=comment_pk)
            serializer = CommentSerializer(comment)
            return Response(serializer.data, status=HTTPStatus.OK)

        article = get_object_or_404(Article, pk=article_pk)
        comments = Comment.objects.filter(article=article)
        serializer = CommentSerializer(comments, many=True)
        return Response(serializer.data, status=HTTPStatus.OK)

    def post(self, request, pk, *args, **kwargs):
        article = get_object_or_404(Article, pk=pk)
        serializer = CommentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(article=article, author_id=1)
            return Response(serializer.data, status=HTTPStatus.CREATED)
        return Response(serializer.errors, status=HTTPStatus.BAD_REQUEST)

    def put(self, request, pk, *args, **kwargs):
        comment = get_object_or_404(Comment, pk=pk)
        data = {
            "text": request.data.get("text", comment.text)
        }
        serializer = CommentSerializer(comment, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=HTTPStatus.OK)
        return Response(serializer.errors, status=HTTPStatus.BAD_REQUEST)

    def delete(self, request, pk, *args, **kwargs):
        comment = get_object_or_404(Comment, pk=pk)
        comment_pk = comment.pk
        comment.delete()
        return Response({"pk": comment_pk}, status=HTTPStatus.NO_CONTENT)
