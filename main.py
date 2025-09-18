"""
TODO:
Create an ASCII to Decimal Converter. DONE

Create a Binary, Decimal, Octal Converter. 

Create a program that reads an image and prints out the pixels.

BONUS / OPTIONAL: Create a program that reads the pixel print-out and regenerates the image.

"""
from tkinter import *
from tkinter import ttk
from tkinter import simpledialog

# Function turn string to decimal
def strToDeci():
    #Variables
    col = 0 

    #Ask for string or character
    string =  simpledialog.askstring("Input","Enter your char or string")
    
    #Build another window to display the ASCII and string
    rt = Tk()
    rt.title("Decimal of Each")
    fr = ttk.Frame(rt, padding=10)
    fr.grid()

    
    # Loop through all character in string, write the character, then below it write the ASCII value of that character
    for i in string:
        char = i
        ascii_val = ord(char)
        ttk.Label(fr, text=char).grid(column=col, row=0)
        ttk.Label(fr, text=ascii_val).grid(column=col, row=1)
        col += 1

    # Quit button
    ttk.Button(fr, text="Quit", command=rt.destroy).grid(column=0, row=3)

    rt.mainloop()


#Decimal <-> Binary <-> Octal
def dbc():
    def redirect():
        try:
            dbcRt.destroy()
        except:
            print("not exist")

        num =  simpledialog.askinteger("Input","Enter your number")
        
        result = convert(chosen.get(), chosen2.get(), num)
        
        rrt = Tk()
        rrt.title("ASCII to Decimal")
        ffr = ttk.Frame(rrt, padding=10)
        ffr.grid()

        ttk.Label(ffr, text=chosen.get()).grid(column=0, row=0)
        ttk.Label(ffr, text="    <->    ").grid(column=1, row=0)
        ttk.Label(ffr, text=chosen2.get()).grid(column=2, row=0)

        ttk.Label(ffr, text=num).grid(column=0, row=1)
        ttk.Label(ffr, text="           ").grid(column=1, row=0)
        ttk.Label(ffr, text=result).grid(column=2, row=1)

        rrt.mainloop()

        
        

    dbcRt = Tk()
    dbcRt.title("Converter")
    dbcfr = ttk.Frame(dbcRt, padding=10)
    dbcfr.grid()

    optionsList = ["Decimal", "Octal", "Binary"]

    chosen = StringVar(dbcRt)
    chosen.set("Select an option")

    chosen2 = StringVar(dbcRt)
    chosen2.set("Select an option")

    menu = OptionMenu(dbcfr, chosen, *optionsList).grid(column=0,row=0)
    menu2 = OptionMenu(dbcfr, chosen2, *optionsList).grid(column=1,row=0)
    
    ttk.Button(dbcfr, text="Done", command=redirect).grid(column=0, row=1)
    ttk.Button(dbcfr, text="Quit", command=dbcRt.destroy).grid(column=1, row=1)

    
    dbcRt.mainloop()

def convert(op1, op2, num):
    # DECIMAL 
    if op1 == "Decimal" :
        match op2:
            case "Decimal":
                result = num
                return result
                 
            case "Octal":
                result = oct(num)
                return result
                 
            case "Binary":
                result = bin(num)
                return result
                 
            case _:
                result = None
                 
    #OCTAL
    if op1 == "Octal" :
        match op2:
            case "Decimal":
                result = str(num)
                result = int(result,8)
                return result
                 
            case "Octal":
                
                result = num
                return result
                 
            case "Binary":
                result = str(num)
                result = int(result,8)
                result = bin(result)
                return result
                 
            case _:
                result = None
                 
    #BINARY
    if op1 == "Binary" :
        match op2:
            case "Decimal":
                result = str(num)
                result = int(result,2)
                return result
                 
            case "Octal":
                result = str(num)
                result = int(result,2)
                result = oct(result)
                return result
                 
            case "Binary":
                result = num
                return result
                 
            case _:
                result = None
                 
    

    



# Main window setup
root = Tk()
root.title("ASCII to Decimal")
frm = ttk.Frame(root, padding=10)
frm.grid()
# Labeling the Button
ttk.Label(frm, text="ASCII to Decimal String").grid(column=0, row=0)
ttk.Label(frm, text="Pixel to Decimal").grid(column=2, row=0)
ttk.Label(frm, text="Decimal <-> Binary <-> Octal").grid(column=4, row=0)

# Space in between text and button
ttk.Label(frm, text="   ").grid(column=1, row=1)
ttk.Label(frm, text="   ").grid(column=1, row=0)
ttk.Label(frm, text="   ").grid(column=3, row=1)
ttk.Label(frm, text="   ").grid(column=3, row=0)
# Button
ttk.Button(frm, text="Str->Dec", command=strToDeci).grid(column=0, row=1)
ttk.Button(frm, text="Img->Dec", command=root.destroy).grid(column=2, row=1)
ttk.Button(frm, text="Others", command=dbc).grid(column=4, row=1)

root.mainloop()


