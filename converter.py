from PIL import Image
import os


sof = input("single image or folder of images? (s/f): ")
if sof == "s":
    print("image to gif converter")
    gif_name = input("how should the gif be named? (without .gif): ")
    pregif = Image.open(input("Enter the image path: "))
    pregif.save(f"{gif_name}.gif", duration=1000, loop=0)

    gif = Image.open(f"{gif_name}.gif")

    gif.show()
elif sof == "f":
    input_folder = input("Enter the folder path: ")
    pregifs = os.listdir(input_folder)
    os.makedirs("output_gifs", exist_ok=True)
    for infolderstuff in pregifs:
        if infolderstuff.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
            fullpath = os.path.join(input_folder, infolderstuff)
            print(fullpath)
            name, filetype = os.path.splitext(infolderstuff)
            donegifs = Image.open(fullpath)
            donegifs.save(f"output_gifs/{name}.gif", duration=1000, loop=0)
            print("done")
        else:
            print(f"Skipping {infolderstuff} as it is not a valid image file.")
