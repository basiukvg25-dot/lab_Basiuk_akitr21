from django.test import TestCase
from django.urls import reverse, resolve
from django.utils import timezone

from .models import Category, Article
from .views import (
    HomePageView,
    ArticleList,
    ArticleCategoryList,
    ArticleDetail,
)


class BlogUrlsTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.category = Category.objects.create(
            category='Innovations',
            slug='innovations',
        )
        cls.pub_date = timezone.datetime(
            2026, 5, 10, 12, 0, tzinfo=timezone.get_current_timezone()
        )
        cls.article = Article.objects.create(
            title='Test Article',
            description='Test description',
            pub_date=cls.pub_date,
            slug='test-article',
            main_page=True,
            category=cls.category,
        )

    def test_home_view_status_code(self):
        url = reverse('home')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_home_url_resolves_home_view(self):
        view = resolve('/')
        self.assertEqual(view.func.view_class, HomePageView)

    def test_articles_list_view_status_code(self):
        url = reverse('articles-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_articles_list_url_resolves_view(self):
        view = resolve('/articles')
        self.assertEqual(view.func.view_class, ArticleList)

    def test_category_view_status_code(self):
        url = reverse('articles-category-list', args=('innovations',))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_category_url_resolves_view(self):
        view = resolve('/articles/category/innovations')
        self.assertEqual(view.func.view_class, ArticleCategoryList)

    def test_article_detail_view_status_code(self):
        url = reverse(
            'news-detail',
            kwargs={
                'year': '2026',
                'month': '05',
                'day': '10',
                'slug': 'test-article',
            },
        )
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_article_detail_url_resolves_view(self):
        view = resolve('/articles/2026/05/10/test-article')
        self.assertEqual(view.func.view_class, ArticleDetail)
