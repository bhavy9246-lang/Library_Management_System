class book:


    def __init__(self,book_id,name,author): 
        self.book_id= book_id 
        self.name =name 
        self.author =author 
        self.available =True 

    def display(self): 
        print("\n--------------------------") 
        print("book ID:", self.book_id) 
        print("name:",    self. name) 
        print("Author:", self.author ) 
        print("status:", "available" if self .available else "Issused") 
        print("----------------------------") 