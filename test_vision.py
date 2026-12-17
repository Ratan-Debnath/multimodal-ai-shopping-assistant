from shopping_agent import describe_product_image

image_path = "honey.png"

try:
    result = describe_product_image(image_path)

    print("\nVISION RESULT:")
    print(result)

except Exception as e:
    print("\nVISION ERROR:")
    print(repr(e))