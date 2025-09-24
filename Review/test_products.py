from Review.product import Product
from Review.products import ListProduct

lp=ListProduct()
lp.add_product(Product(100,"Product 1", 200, 10))
lp.add_product(Product(150,"Product 2", 100, 15))
lp.add_product(Product(200,"Product 3", 50, 20))
lp.add_product(Product(250,"Product 4", 150, 25))
lp.add_product(Product(300,"Product 5", 170, 55))
print("List of Products:")
lp.print_prroducts()
lp.desc_sort_products()
print("List of Products after descending sort:")
lp.print_prroducts()
lp.print_prroducts()
lp.desc_sort_products2()