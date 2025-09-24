from Review.product import Product

p1=Product(100,"Thuoc lao", 4, 20)
#xuất p1 ra mh
print(p1)

p2=Product(200, "Thuoc tri ghe", 5, 30)
p1=p2
print("thông tin của p1=")
print(p1)
p1.name="Thuoc tang tu trong"
print("thong tin cua p2")
print(p2)