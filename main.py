"""A python based barcode generator"""

import os
import qrcode


def generate_qrcode():
    """A function to generate QR-codes using the qrcode library"""
    # Get link
    link = input("Enter link/text or type 'quit' to exit: ")
    if link.lower() == "quit":
        print("Goodbye!")
        return

    # Get barcode name
    image_name = input("Enter name of barcode or leave blank: ")
    if image_name:
        split = image_name.split(".")

        if not split[-1].lower() == "png":
            image_name = image_name + ".png"
    else:
        image_name = "qrcode.png"

    # Create qrcodes folder if it doesn't exist
    folder_path = "qrcodes"
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

    # Generate the QR code
    image = qrcode.make(link)

    # Save the image in the 'qrcodes' folder
    image_path = os.path.join(folder_path, image_name)
    image.save(image_path)

    print(
        f"Barcode {image_name} has been generated successfully in the '{folder_path}' folder!")


def main():
    """Python file main() function"""
    generate_qrcode()


if __name__ == "__main__":
    main()
