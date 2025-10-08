from django.urls import path
from .views import (
    RegisterView,
    UserListView,
    UserDetailDeleteView,
    CategoryListCreateView,
    ExpenseListCreateView,
    ExpenseSummaryView,
)

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("users/", UserListView.as_view(), name="user-list"),
    path("users/<int:pk>/", UserDetailDeleteView.as_view(), name="user-detail-delete"),
    path("categories/", CategoryListCreateView.as_view(), name="category-list-create"),
    path("expenses/", ExpenseListCreateView.as_view(), name="expense-list-create"),
    path("expenses/summary/", ExpenseSummaryView.as_view(), name="expense-summary"),
]
