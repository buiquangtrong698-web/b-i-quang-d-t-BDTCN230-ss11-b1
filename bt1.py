product_info = ("SP001", "Áo polo nam", "Size L", 299000)
product_code = product_info[0]
product_name = product_info[1]
product_len = len(product_info)
updated_product_info = (
    product_info[0],
    product_info[1],
    product_info[2],
    279000
)
print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_len)
print("Thông tin sản phẩm sau cập nhật:", updated_product_info)