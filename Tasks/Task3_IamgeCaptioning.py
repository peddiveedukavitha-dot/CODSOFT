def generate_caption(image_name):
    image_name = image_name.lower()

    if "dog" in image_name:
        return "A cute dog is in the image."
    elif "cat" in image_name:
        return "A beautiful cat is sitting."
    elif "car" in image_name:
        return "A car is parked on the road."
    elif "person" in image_name:
        return "A person is standing."
    else:
        return "An interesting image."

print("Simple Image Caption Generator")
image = input("Enter image name (example: dog.jpg): ")

caption = generate_caption(image)
print("Caption:", caption)
