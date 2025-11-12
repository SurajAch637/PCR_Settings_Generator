
#Let's create a function that takes in a primer sequence and outputs the melting temperature of the primer:
def melting_temperature_calculator(primer_sequence):
    """
    INPUT: primer_sequence
    OUTPUT: Melting temperature for PCR reaction
    """
    #let's set up a counter for each possible nucleotide in the primer sequence
    G_counter = 0
    C_counter = 0
    T_counter = 0
    A_counter = 0
    #now let's go through each position in the primer sequence and count how many times each nucleotide appears in the primer sequence
    result = True

    for x in primer_sequence:
        if x == "G":
            G_counter = G_counter + 1
        elif x == "C":
            C_counter = C_counter + 1
        elif x =="T":
            T_counter = T_counter + 1
        elif x == "A":
            A_counter = A_counter + 1
        else:
            result = False
            break
    #now to calculate the melting temperature, we take the counts and use the formula:
    if result != False:
        melting_temperature = (4*(G_counter + C_counter)) + (2*(T_counter + A_counter))
        result = melting_temperature

    return result
#first let's test a regular primer sequence with all the possible base pair combinations:
y = "ATCG"
assert (melting_temperature_calculator(y)) == 12
#let's next test a primer that only contains A and T basepairs:
y = "AATT"
assert (melting_temperature_calculator(y)) == 8
#let's next test for a primer that only contains G and C basepairs:
y = "CCGG"
assert (melting_temperature_calculator(y)) == 16
#let's next test for invalid primer sequences:
y = "CCG3"
assert (melting_temperature_calculator(y)) == False
#let's test for primer sequences with just A's and T's or just C's and G's
y = "AATT"
assert(melting_temperature_calculator(y)) == 8

#this is a function that will calculate the annealing temperature
def annealing_temperature_calculator(forward_primer, reverse_primer):
    """
    INPUT: Forward primer and reverse primer
    OUTPUT:Annealing temperature for PCR reaction
    """
    #let's call the melting temperature calculator functions so we can then use the melting temperatures to calculate the annealing temperature
    melting_point_of_forward_primer = melting_temperature_calculator(forward_primer)
    melting_point_of_reverse_primer = melting_temperature_calculator(reverse_primer)
    #now as long as these values are not False, let's use them in out calculation to calculate annealing temperature
    if (melting_point_of_forward_primer != False) and (melting_point_of_reverse_primer != False):
        annealing_temp = ((melting_point_of_forward_primer + melting_point_of_reverse_primer)/2)-5
    else:
        annealing_temp = False
    #here we either return a correct annealing temperature or we return a false value
    return annealing_temp

#let's test the annealing temperature of two correctly formatted sequences:
y = annealing_temperature_calculator("AATT", "CCGG")
assert y == 7
#let's now test the annealing temperature of two incorrectly formatted sequences:
y = annealing_temperature_calculator("AA3T", "C2GG")
assert y == False
#let's now test the annealing temperature of one incorrectly formatted sequences:
y = annealing_temperature_calculator("AAGT", "C2GG")
assert y == False



#Let's now define a function that will calculate the amount of DNA you need to add based on your concentration (polymerase dependent):

#users enter the polymerase name and then the number for DNA concentration but we just assume it was in ng/uL
def dna_amount_to_add(polymerase, dna_concentration):
    """
    INPUT: The polymerase you're using and the concentration of your template DNA
    OUTPUT: The amount of DNA you have to add to PCR reaction mix in ng/uL
    """
    #let's calculate DNA amount for a phusion reaction
    if polymerase == "P":

        amount = float(10/dna_concentration)
    #let's calculate the DNA amount for a kapa reaction
    elif polymerase == "K":

        amount = float(1/dna_concentration)

    #calculate extension time for phire
    elif polymerase == "F":

        amount = "Please pick 1 colony and add it to master mix!"

    #calculate extension time for taq polymerase
    elif polymerase == "T":
        amount = "Please pick 1 colony and add it to master mix!"
    else:
        amount = False
    #function should either return the amount to add or a false value if user inputted invalid entry
    return amount

#let's test how much DNA to add for a phusion reaction:
assert (dna_amount_to_add("P", 30)) == 0.3333333333333333
#let's test how much DNA to add for a kapa reaction:
assert (dna_amount_to_add("K", 30)) == 0.03333333333333333
#let's test how much DNA to add for a phire reaction:
assert (dna_amount_to_add("F", 30)) == "Please pick 1 colony and add it to master mix!"
#let's test how much DNA to add for a Taq reaction:
assert (dna_amount_to_add("T", 30)) == "Please pick 1 colony and add it to master mix!"
#let's test if they use invalid input:
assert (dna_amount_to_add("H", 30)) == False

#now let's define a function that calculates the extension time of a PCR reaction IF amplicon length is known:
#users need to enter their PCR product lenth in kilobases and returns time in seconds or minutes!
#P for phusion, K for Kapa, F for Phire, and T for Taq --> keep these consistent in the menu options
#here you need users to input type of polymerase, the length of pcr product, and format of the time they want so minutes vs seconds (M or S)
def pcr_product_length(polymerase, pcr_length, time_format):
    """
    INPUT:The polymerase you're using, the size of your PCR product and the format you want your time in (seconds vs minutes), phire will work only for seconds - even if they input M it will still give the reaction condition in S
    OUTPUT: The extension time for your PCR reaction protocol
    """
    extension_time = True
    #calculate extenstion time for phusion polymerase

    if polymerase == "P":

        extension_time = pcr_length * 30

    #for Kapa, the extension time and the final extension time are equal to each other so can use the same function
    elif polymerase == "K":

        extension_time = pcr_length * 60

    #calculate extension time for phire
    elif polymerase == "F":

        extension_time = 20

    #calculate extension time for taq polymerase
    elif polymerase == "T":
        extension_time = 60
    else:
        extension_time = False
    #if user wants their time in minutes, we need to convert seconds to minutes
    if extension_time != False:
        #PHIRE TIME CAN ONLY BE GIVEN IN SECONDS
        if time_format == "M":
            if (polymerase != "F"):
                extension_time = extension_time/60
            else:
                extension_time = extension_time
        else:
            extension_time = extension_time
    #so here we return either a valid extension time or a false value
    return extension_time

#let's test the extension time for a phusion reaction in seconds:3
assert (pcr_product_length("P", 2, "S")) == 60
#let's test the extension time for a kapa reaction in minutes:
assert (pcr_product_length("K", 3, "M")) == 3
#let's test the extension time for a phire reaction in minutes --> should just give time in seconds:
assert (pcr_product_length("F", 2, "M")) == 20
#Let's test the extension time for a taq reaction in minutes:
assert (pcr_product_length("T", 2, "M")) == 1

#FOR THE GRAPHICAL USER INTERFACE, ALTHOUGH WE DID CODE IT OURSELVES, TO LEARN HOW TO CODE IT WE USED THIS VIDEO: https://www.youtube.com/watch?v=ibf5cx221hk From this video, we were able to learn all the things tkinter could do and how we should be formatting our code to get our intended results
#to make the graphical user interface, we can import the tkinter package and as tk just so it's easier to call later
import tkinter as tk
#here we call the messagebox so we can have messageboxes pop up
from tkinter import messagebox

class MyGUI:

    def __init__(self):

        #this let's us create a window
        self.root = tk.Tk()
        #this let's us assign a title to the window
        self.root.title("PCR settings generator")
        #let's set up the program title
        self.label = tk.Label(self.root, text = "Welcome Scientist! Please pick your polymerase from the menu below to get started with the PCR program generator - Works best for microbiology!", font = ("Times New Roman", 12))
        self.label.pack(padx=20, pady=20)
        #let's create a textbox where users have to enter the forward and reverse primers and all other data
        self.textbox = tk.Text(self.root, height = 7, font=("Times New Roman", 16))
        self.textbox.pack(padx=10,pady=10)
        #let's create a selection menu for each polymerase
        #so these are all the checkboxes for each polymerase and if you check it then it assigns check_state variable a value of 1 but if that specific check box for the polymerase is left empty then it is assigned a value of 0
        self.check_state = tk.IntVar()
        self.check = tk.Checkbutton(self.root, text = "P (Phusion)", font = ("Times New Roman", 16), variable = self.check_state)
        self.check.pack(padx=10, pady=10)

        self.check_state2 = tk.IntVar()
        self.check2 = tk.Checkbutton(self.root, text = "K (Kapa)", font = ("Times New Roman", 16), variable = self.check_state2)
        self.check2.pack(padx=10, pady=10)

        self.check_state3 = tk.IntVar()
        self.check3 = tk.Checkbutton(self.root, text = "F (Phire) ", font = ("Times New Roman", 16), variable = self.check_state3)
        self.check3.pack(padx=10, pady=10)

        self.check_state4 = tk.IntVar()
        self.check4 = tk.Checkbutton(self.root, text = "T (DreamTaq) ", font = ("Times New Roman", 16), variable = self.check_state4)
        self.check4.pack(padx=10, pady=10)


        #let's now create the button associated
        #if a user presses this button, then it calls the show_message function and the show_message function is given different values based off what check box was clicked because if the check_state had a value of 1 then it will display that message
        self.button = tk.Button(self.root, text = "P (Phusion)", font = ("Times New Roman", 16), command = self.show_message) #no brackets after show_message because we are not calling the functoion, just passing it as a parameter
        self.button.pack(padx=10,pady=10)

        self.button1 = tk.Button(self.root, text = "K (Kapa)", font = ("Times New Roman", 16), command = self.show_message) #no brackets after show_message because we are not calling the functoion, just passing it as a parameter
        self.button1.pack(padx=10,pady=10)

        self.button2 = tk.Button(self.root, text = "F (Phire)", font = ("Times New Roman", 16), command = self.show_message) #no brackets after show_message because we are not calling the functoion, just passing it as a parameter
        self.button2.pack(padx=10,pady=10)

        self.button3 = tk.Button(self.root, text = "T (Dreamtaq)", font = ("Times New Roman", 16), command = self.show_message) #no brackets after show_message because we are not calling the functoion, just passing it as a parameter
        self.button3.pack(padx=10,pady=10)

        self.root.mainloop()
    #here we write the function that based off the check boxes, will print different things to the message box
    def show_message(self):
        """
        INPUT: BASED OFF WHAT THE USER CHECKED, the variable check_state is given a value of either 0 if it was not checked or 1 if it was checked.
        OUTPUT: Your final PCR conditions based off the polymerase you checked off and the button you pressed
        """
        if self.check_state.get() == 1:
              #here we just get our variables by reading each line in the textbox the users inputted
            forward_primer = self.textbox.get("1.0", "1.end").strip()
            reverse_primer = self.textbox.get("2.0", "2.end").strip()
            pcr_product_lengths = self.textbox.get("3.0", "3.end").strip()
            time_format = self.textbox.get("4.0", "4.end").strip()
            dna_conc = self.textbox.get("5.0", "5.end").strip()
            file_out = self.textbox.get("6.0", "6.end").strip()
            file_name = self.textbox.get("7.0", "7.end").strip()

            #call the melting temperature and annealing temperature functions defined before
            dtemp = melting_temperature_calculator(forward_primer)
            atemp = annealing_temperature_calculator(forward_primer, reverse_primer)
            #HERE let's just do some error testing where we can make sure that the primers only contained A/C/T/G and that the PCR product length was just a number and that the DNA concentration was just a number
            if dtemp == False or atemp == False or pcr_product_lengths.isnumeric() == False or dna_conc.isnumeric() == False:
                messagebox.showinfo(title = "Final PCR conditions", message= "Something went wrong, please make sure everything is entered per the instructions!")

            else:
                #here based off if we have valid melting and annealing temps, we will move forward through the functions and getting our PCR settings
                etime = pcr_product_length("P", int(pcr_product_lengths), time_format)

                needed_dna = dna_amount_to_add("P", float(dna_conc))
                amount_water = 20 - 12 - int(needed_dna)
                #here we just assign all our print statements to variables so we can have them prompt in the message box
                vt = (" ")
                a = "The reaction conditions are as follows: 10uL of Phusion hifi MasterMix"
                b = "1uL of Forward Primer " + str(forward_primer) + " 1uL of Reverse Primer " + str(reverse_primer)
                c = str(needed_dna) + " uL DNA "
                d = str(amount_water) + " uL water"
                e = "Start with an initial Denaturation for 20 S at " + str(dtemp) + " °C"
                f= "Then, perform 30 cycles of:"
                g = "Denaturation for 10 S at " + str(dtemp) + " °C"
                h = "Annealing for 30 S at " + str(atemp) + " °C"
                i = "Extension for " + str(etime) + " " + str(time_format) + " at 72°C"
                j = "End the cycle with a final Extension for 10 M at 72°C"

                messagebox.showinfo(title = "Final PCR conditions", message= a + " " + b + " " + c + " " + d + " " + e + " " + f + " " + g + " " + h + " " + i + " " + j)
                #if user wants to output settings to a file, we do that here.
                if file_out == "yes":
                    my_file = open(file_name, "a")
                    my_file.write( "\n " + a + "\n" + b + "\n" + c + "\n" + d  + "\n" + e + "\n" + f + "\n" + g + "\n" + h+ "\n" + i + "\n" + j)
                    my_file.close()
        #THE GENERAL COMMENTS SAYING WHAT EVERYTHING DOES IS THE SAME FOR THE REST OF THE ELIF statements as they were for the first if!
        elif self.check_state2.get() == 1:

            forward_primer = self.textbox.get("1.0", "1.end").strip()
            reverse_primer = self.textbox.get("2.0", "2.end").strip()
            pcr_product_lengths = self.textbox.get("3.0", "3.end").strip()
            time_format = self.textbox.get("4.0", "4.end").strip()
            dna_conc = self.textbox.get("5.0", "5.end").strip()
            file_out = self.textbox.get("6.0", "6.end").strip()
            file_name = self.textbox.get("7.0", "7.end").strip()
            dtemp = melting_temperature_calculator(forward_primer)
            atemp = annealing_temperature_calculator(forward_primer, reverse_primer)
            if dtemp == False or atemp == False or pcr_product_lengths.isnumeric() == False or dna_conc.isnumeric() == False:
                messagebox.showinfo(title = "Final PCR conditions", message= "Something went wrong, please make sure everything is entered per the instructions!")
            else:

                etime = pcr_product_length("K", int(pcr_product_lengths), time_format)

                needed_dna = dna_amount_to_add("K", float(dna_conc))
                amount_water = 25 - 14 - int(needed_dna)
                vt = (" ")
                a = "The reaction conditions are as follows: 12.5uL of Kapa hifi MasterMix"
                b = "0.75uL of Forward Primer " + str(forward_primer) + " 0.75uL of Reverse Primer " + str(reverse_primer)
                c = str(needed_dna) + " uL DNA "
                d = str(amount_water) + " uL water"
                e = "Start with an initial Denaturation for 3 M at " + str(dtemp) + " °C"
                f= "Then, perform 25 cycles of:"
                g = "Denaturation for 20 S at " + str(dtemp) + " °C"
                h = "Annealing for 15 S at " + str(atemp) + " °C"
                i = "Extension for " + str(etime) + " " + str(time_format) + " at 72°C"
                j = "End the cycle with a final Extension for " + str(etime) + str(time_format) + " at 72°C"

                messagebox.showinfo(title = "Final PCR conditions", message= a + " " + b + " " + c + " " + d + " " + e + " " + f + " " + g + " " + h + " " + i + " " + j)
                if file_out == "yes":
                    my_file = open(file_name, "a")
                    my_file.write( "\n " + a + "\n" + b + "\n" + c + "\n" + d  + "\n" + e + "\n" + f + "\n" + g + "\n" + h+ "\n" + i + "\n" + j)
                    my_file.close()



        elif self.check_state3.get() == 1:

            forward_primer = self.textbox.get("1.0", "1.end").strip()
            reverse_primer = self.textbox.get("2.0", "2.end").strip()
            pcr_product_lengths = self.textbox.get("3.0", "3.end").strip()
            time_format = self.textbox.get("4.0", "4.end").strip()
            dna_conc = self.textbox.get("5.0", "5.end").strip()
            file_out = self.textbox.get("6.0", "6.end").strip()
            file_name = self.textbox.get("7.0", "7.end").strip()
            dtemp = melting_temperature_calculator(forward_primer)
            atemp = annealing_temperature_calculator(forward_primer, reverse_primer)
            if dtemp == False or atemp == False or pcr_product_lengths.isnumeric() == False or dna_conc.isnumeric() == False:
                messagebox.showinfo(title = "Final PCR conditions", message= "Something went wrong, please make sure everything is entered per the instructions!")
            else:

                etime = pcr_product_length("F", int(pcr_product_lengths), time_format)

                needed_dna = dna_amount_to_add("F", float(dna_conc))
                amount_water = 20 - 10.4
                #now we can give them the final results!
                vt = (" ")
                a = "The reaction conditions are as follows: 10uL of Phire hifi MasterMix"
                b = "0.2uL of Forward Primer " + str(forward_primer) + " 0.2uL of Reverse Primer " + str(reverse_primer)
                c = "Add one colony of bacteria/yeast/microorganism to pcr reaction mix"
                d = str(amount_water) + " uL water"
                e = "Start with an initial Denaturation for 5 M at " + str(dtemp) + " °C"
                f= "Then, perform 40 cycles of:"
                g = "Denaturation for 5 S at " + str(dtemp) + " °C"
                h = "Annealing for 5 S at " + str(atemp) + " °C"
                i = "Extension for " + str(etime) + " " + str(time_format) + " at 72°C"
                j = "End the cycle with a final Extension for 1 M at 72°C"

                messagebox.showinfo(title = "Final PCR conditions", message= a + " " + b + " " + c + " " + d + " " + e + " " + f + " " + g + " " + h + " " + i + " " + j)
                if file_out == "yes":
                    my_file = open(file_name, "a")
                    my_file.write( "\n " + a + "\n" + b + "\n" + c + "\n" + d  + "\n" + e + "\n" + f + "\n" + g + "\n" + h+ "\n" + i + "\n" + j)
                    my_file.close()

        elif self.check_state4.get() == 1:

            forward_primer = self.textbox.get("1.0", "1.end").strip()
            reverse_primer = self.textbox.get("2.0", "2.end").strip()
            pcr_product_lengths = self.textbox.get("3.0", "3.end").strip()
            time_format = self.textbox.get("4.0", "4.end").strip()
            dna_conc = self.textbox.get("5.0", "5.end").strip()
            file_out = self.textbox.get("6.0", "6.end").strip()
            file_name = self.textbox.get("7.0", "7.end").strip()
            dtemp = melting_temperature_calculator(forward_primer)
            atemp = annealing_temperature_calculator(forward_primer, reverse_primer)
            if dtemp == False or atemp == False or pcr_product_lengths.isnumeric() == False or dna_conc.isnumeric() == False:
                messagebox.showinfo(title = "Final PCR conditions", message= "Something went wrong, please make sure everything is entered per the instructions!")
            else:

                etime = pcr_product_length("F", int(pcr_product_lengths), time_format)

                needed_dna = dna_amount_to_add("F", float(dna_conc))
                #an finally the amount of water needed
                amount_water = 50 - 27

                #now we can give them the final results!
                vt = (" ")
                a = "The reaction conditions are as follows: 25uL of DreamTaq hifi MasterMix"
                b = "1uL of Forward Primer " + str(forward_primer) + " 1uL of Reverse Primer " + str(reverse_primer)
                c = "The total volume for this reaction is for 10 reactions, pipette a tenth of the reaction mixture into each PCR strip and add 1 colony of bacteria/yeast/microorganism to each strip"
                d = str(amount_water) + " uL water"
                e = "Start with an initial Denaturation for 3 M at " + str(dtemp) + " °C"
                f= "Then, perform 35 cycles of:"
                g = "Denaturation for 30 S at " + str(dtemp) + " °C"
                h = "Annealing for 35 S at " + str(atemp) + " °C"
                i = "Extension for " + str(etime) + " " + str(time_format) + " at 72°C"
                j = "End the cycle with a final Extension for 10 M at 72°C"
                messagebox.showinfo(title = "Final PCR conditions", message= a + " " + b + " " + c + " " + d + " " + e + " " + f + " " + g + " " + h + " " + i + " " + j)
                if file_out == "yes":
                    my_file = open(file_name, "a")
                    my_file.write( "\n " + a + "\n" + b + "\n" + c + "\n" + d  + "\n" + e + "\n" + f + "\n" + g + "\n" + h+ "\n" + i + "\n" + j)
                    my_file.close()
        else:
            messagebox.showinfo(title = "Final PCR conditions", message= "Please make sure to check a button first!")

MyGUI()