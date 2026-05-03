class BaseProduct:
    
    def __init__(self, stock_code, price, weight, stock_amount):
        self.stock_code = stock_code
        self.price = price
        self.weight = weight
        self.stock_amount = stock_amount
        
    @property
    def stock_code(self):
        return self._stock_code
    
    @stock_code.setter
    def stock_code(self, value):
        if not str(value).startswith("STK"):
            raise ValueError("Stok kodu 'STK' ile başlamalıdır.")
        self._stock_code = value
    @property
    def price(self):
        return self._price
    
    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Fiyat negatif olamaz.")
        self._price = value
        
    @property
    def weight(self):
        return self._weight
        
    @weight.setter
    def weight(self, value):
        if value < 0:
            raise ValueError("Ağırlık negatif olamaz.")
        self._weight = value
        
    @property
    def stock_amount(self):
        return self._stock_amount
        
    @stock_amount.setter
    def stock_amount(self, value):
        if value < 0:
            raise ValueError("Stok miktarı negatif olamaz.")
        self._stock_amount = value
    
    def calculate_shipping(self):
        return self.weight * 10
    
    def __str__(self):
        return f"Stok Kodu: {self.stock_code}, Fiyat: {self.price}, Ağırlık: {self.weight}, Stok Miktarı: {self.stock_amount}"
    
class ElectronicProduct(BaseProduct):
    
    def __init__(self, stock_code, price, weight, stock_amount, warranty_period):
        super().__init__(stock_code, price, weight, stock_amount)
        self.warranty_period = warranty_period
        
    def calculate_shipping(self):
        return super().calculate_shipping() + 50
    
    def __str__(self):
        return super().__str__() + f", Garanti Süresi: {self.warranty_period} Ay"
    
class FoodProduct(BaseProduct):
    
    def __init__(self, stock_code, price, weight, stock_amount, expiry_date):
        super().__init__(stock_code, price, weight, stock_amount)
        self.expiry_date = expiry_date
        
    def calculate_shipping(self):
        return super().calculate_shipping() * 1.5
    
    def __str__(self):
        return super().__str__() + f", Son Kullanma Tarihi: {self.expiry_date}"
    
class HazardousProduct(BaseProduct):
    
    def __init__(self, stock_code, price, weight, stock_amount, safety_level):
        super().__init__(stock_code, price, weight, stock_amount)
        self.safety_level = safety_level
        
    def calculate_shipping(self):
        return super().calculate_shipping() + (self.weight * int(self.safety_level) * 5)
    
    def __str__(self):
        return super().__str__() + f", Güvenlik Seviyesi: {self.safety_level}"
    
class InventoryManager:
    
    def __init__(self):
        self._products = []
        self._index = 0
        
    def add_product(self, product):
        self._products.append(product)
        print(f"{product.stock_code} stok kodlu ürün envantere eklendi.")
        
    def __iter__(self):
        self._index = 0
        return self
    
    def __next__(self):
        if self._index < len(self._products):
            result = self._products[self._index]
            self._index += 1
            return result
        raise StopIteration
        
class LogisticsProcessor:
    
    @staticmethod
    def calculate_and_print_cost(product):
       cost = product.calculate_shipping()
       print(f"{product.stock_code} stok kodlu ürünün nakliye maliyeti: {cost} TL")
       
    @staticmethod
    def get_critical_stock(inventory_manager, threshold = 10):
        for product in inventory_manager:
            if product.stock_amount < threshold:
                yield product

def get_valid_input(prompt, cast_type, validation_func=None, error_msg="Geçersiz giriş!"):
    while True:
        try:
            value = cast_type(input(prompt))
            if validation_func and not validation_func(value):
                print(f"Hata: {error_msg}")
                continue
            return value
        except ValueError:
            print("Hata: Lütfen geçerli bir değer giriniz.")
                
def main():
    manager = InventoryManager()
    processor = LogisticsProcessor()
    
    while True:
        print("\n--- Akıllı Depo ve Lojistik Takip Sistemi ---")
        print("1. Ürün Ekle")
        print("2. Ürünleri Listele")
        print("3. Lojistik Maliyetlerini Hesapla")
        print("4. Kritik Stok Uyarısı (Generator Testi)")
        print("5. Çıkış")
        
        choice = input("Seçiminiz: ")
        
        if choice == "1":
            print("\n--- Ürün Türleri: ---")
            print("1. Elektronik")
            print("2. Gıda")
            print("3. Tehlikeli Madde")
            
            while True:
                product_type = input("Seçiminiz: ")
                if product_type in ["1", "2", "3"]:
                    break
                print("Hata: Geçersiz ürün türü! Lütfen 1, 2 veya 3 girin.")
            
            try:
                code = get_valid_input("Stok Kodu (örn: STK001): ", str, lambda x: x.startswith("STK"), "Stok kodu 'STK' ile başlamalıdır.")
                price = get_valid_input("Fiyat: ", float, lambda x: x >= 0, "Fiyat negatif olamaz.")
                weight = get_valid_input("Ağırlık (kg): ", float, lambda x: x >= 0, "Ağırlık negatif olamaz.")
                stock_amount = get_valid_input("Stok Miktarı: ", int, lambda x: x >= 0, "Stok miktarı negatif olamaz.")
                
                if product_type == "1":
                    warranty = get_valid_input("Garanti Süresi (ay): ", int, lambda x: x >= 0, "Garanti süresi negatif olamaz.")
                    product = ElectronicProduct(code, price, weight, stock_amount, warranty)
                    manager.add_product(product)
                elif product_type == "2":
                    expiry = input("Son Kullanma Tarihi (YYYY-MM-DD): ")
                    product = FoodProduct(code, price, weight, stock_amount, expiry)
                    manager.add_product(product)
                elif product_type == "3":
                    safety = get_valid_input("Güvenlik Seviyesi: ", int, lambda x: x > 0, "Güvenlik seviyesi pozitif bir tam sayı olmalıdır.")
                    product = HazardousProduct(code, price, weight, stock_amount, safety)
                    manager.add_product(product)
                
            except ValueError as e:
                print(f"Hata: {e}")
            
            input("\nAna menüye dönmek için Enter'a basın...")
                
        elif choice == "2":
            print("\n--- Ürün Listesi ---")
            count = 0
            for product in manager:
                print(product)
                count += 1
            if count == 0:
                print("Depoda ürün bulunmamaktadır.")
            input("\nAna menüye dönmek için Enter'a basın...")
            
        elif choice == "3":
            print("\n--- Lojistik Maliyetleri ---")
            for product in manager:
                processor.calculate_and_print_cost(product)
            input("\nAna menüye dönmek için Enter'a basın...")
                
        elif choice == "4":
            print("\n--- Kritik Stok Uyarısı ---")
            critical_products = processor.get_critical_stock(manager, 10)
            found = False
            for p in critical_products:
                print(f"Dikkat! {p.stock_code} stok kodlu ürün kritik seviyede: {p.stock_amount} adet kaldı.")
                found = True
            if not found:
                print("Kritik seviyede ürün bulunmamaktadır.")
            input("\nAna menüye dönmek için Enter'a basın...")
                
        elif choice == "5":
            print("Çıkış yapılıyor...")
            break
        else:
            print("Geçersiz seçim!")
            
if __name__ == "__main__":
    main()