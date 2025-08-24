txt_data="I want more pizza,im still hungry!"
file_path="output.txt"

with open(file_path,"w") as file:

    file.write(txt_data)
    print(f"txt file {file_path} is ready!")

try:
    with open(file_path,"a") as file:
        file.write(txt_data.upper())  
        print(f"txt file {txt_data}is a go!")
except FileExistsError:
    print("That file has already been changed!")          