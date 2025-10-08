from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, generics
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404
from django.db.models import Sum
from .serializers import RegisterSerializer, UserSerializer, CategorySerializer, ExpenseSerializer
from .models import Category, Expense
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Category, Expense
from django.db.models import Sum
from django.contrib import messages

def home(request):
    return HttpResponse("Welcome to Expense Tracker API")


class RegisterView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({"message": "User registered successfully.", "user": UserSerializer(user).data}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class UserListView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class UserDetailDeleteView(APIView):
    def get(self, request, pk):
        user = get_object_or_404(User, pk=pk)
        return Response(UserSerializer(user).data)

    def delete(self, request, pk):
        user = get_object_or_404(User, pk=pk)
        user.delete()
        return Response({"message": "User deleted."}, status=status.HTTP_204_NO_CONTENT)

class CategoryListCreateView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class ExpenseListCreateView(generics.ListCreateAPIView):
    queryset = Expense.objects.all()
    serializer_class = ExpenseSerializer

class ExpenseSummaryView(APIView):
    def get(self, request):
        qs = Expense.objects.values("category__name").annotate(total=Sum("amount"))
        result = {item["category__name"]: float(item["total"]) for item in qs}
        return Response(result)
    
def home(request):
    return render(request, 'home.html')

# Register User
def register_page(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        if len(username) < 5:
            messages.error(request, "Username must be at least 5 characters")
        elif len(password) < 8:
            messages.error(request, "Password must be at least 8 characters")
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            messages.success(request, "User registered successfully!")
            return redirect('home')
    return render(request, 'register.html')

# Expense Management
def expenses_page(request):
    categories = Category.objects.all()
    expenses = Expense.objects.select_related('category').all()
    summary = Expense.objects.values('category__name').annotate(total=Sum('amount'))
    total = sum([s['total'] for s in summary])

    if request.method == 'POST':
        title = request.POST['title']
        amount = request.POST['amount']
        category_id = request.POST['category']
        date = request.POST['date']
        Expense.objects.create(title=title, amount=amount, category_id=category_id, date=date)
        messages.success(request, "Expense added!")
        return redirect('expenses_page')

    return render(request, 'expenses.html', {
        'categories': categories,
        'expenses': expenses,
        'summary': summary,
        'total': total,
    })
