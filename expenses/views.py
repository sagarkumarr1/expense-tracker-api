from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum
from .models import Expense
from .serializers import ExpenseSerializer

class ExpenseListCreateView(generics.ListCreateAPIView):
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Expense.objects.filter(user=self.request.user)
        
        # Filter by category
        category = self.request.query_params.get('category')
        if category:
            queryset = queryset.filter(category=category)
        
        # Filter by date
        date = self.request.query_params.get('date')
        if date:
            queryset = queryset.filter(date=date)

        # Filter by month
        month = self.request.query_params.get('month')
        if month:
            queryset = queryset.filter(date__month=month)

        return queryset

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ExpenseDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user)


class ExpenseSummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        expenses = Expense.objects.filter(user=request.user)
        
        total = expenses.aggregate(Sum('amount'))['amount__sum'] or 0
        
        by_category = {}
        for cat, _ in Expense.CATEGORY_CHOICES:
            cat_total = expenses.filter(category=cat).aggregate(
                Sum('amount'))['amount__sum'] or 0
            by_category[cat] = float(cat_total)

        return Response({
            'total_expenses': float(total),
            'by_category': by_category,
            'total_transactions': expenses.count()
        })