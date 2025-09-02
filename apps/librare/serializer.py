from rest_framework import serializers
from apps.librare.models import Library, Book, Author, Reader, Borrowing

class LibrarySerilizer(serializers.ModelSerializer):
    class Meta:
        model = Library
        filter = ['id', 'title','description','image']

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'

class BookDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields ="__all__"# ["id",'title', 'desscription','price','author']

class  ReaderSerializer(serializers.ModelSerializer):
    reader = serializers.PrimaryKeyRelatedField(read_only=True)
    book = serializers.PrimaryKeyRelatedField(queryset=Book.objects.all())

    class Meta:
        model = Borrowing
        fields ="__all__"# ['id','reader','book','borrowed_at','return_date','returned']
    class ReaderSerializer(serializers.ModelSerializer):
        class Meta:
         model =  Borrowing
         fields = "__all__" #['id', 'reader_name', 'book']  # пример полей из модели

        def create(self,validate_data):
            user = self.context['request'].user
            reader = Reader.objects.get(user=user)
            validate_data['reader']=reader

            book =  validate_data['book']
            if book.valiladle_copies <=0:
                raise serializers.ValidationError("Нет книг") 

            borrowing = Borrowing.objects.create(**validate_data)
            return borrowing              
