from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (UserProfileViewSet, CategoryListAPIView, CategoryDetailAPIView,
                    CountryViewSet, DirectorViewSet, ActorViewSet,
                    MovieViewSet, MovieVideoViewSet, MovieFrameViewSet,
                    RatingViewSet, ReviewViewSet,
                    FavoriteViewSet, FavoriteItemViewSet, HistoryViewSet, GenreDetailAPIView
                    )


router = DefaultRouter()

router.register(r'users', UserProfileViewSet)
router.register(r'genres', GenreDetailAPIView)
router.register(r'countries', CountryViewSet)
router.register(r'directors', DirectorViewSet)
router.register(r'actors', ActorViewSet)
router.register(r'movies', MovieViewSet)
router.register(r'movie-videos', MovieVideoViewSet)
router.register(r'movie-frames', MovieFrameViewSet)
router.register(r'ratings', RatingViewSet)
router.register(r'reviews', ReviewViewSet)
router.register(r'favorites', FavoriteViewSet)
router.register(r'favorite-items', FavoriteItemViewSet)
router.register(r'history', HistoryViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('category/',CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('genre/<int:pk>/', GenreDetailAPIView.as_view(), name='genre_detail'),
]
