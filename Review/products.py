class ListProduct:
    def __init__(self):
        self.products = []
    def add_product(self,p):
        self.products.append(p)
    def print_prroducts(self):
        for p in self.products:
            print(p)
    # sắp xếp sp theo đơn giá giảm dần
    def desc_sort_products(self):
        for i in range(0, len(self.products)):
            for j in range(i+1, len(self.products)):
                pi=self.products[i]
                pj=self.products[j]
                if pi.price < pj.price:
                    self.products[j]=pi
                    self.products[i]=pj
    def desc_sort_products2(self):
        i=round(len(self.products)/2)
        for i in range(0, len(self.products)):
            pi=self.products[i]
            pj=self.products[i+1]
            if pi.price < pj.price:
                self.products[i] = pi
                self.products[i+1] = pj