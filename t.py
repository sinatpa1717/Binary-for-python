class Binary:
    def __init__(self, input_user):
        self.input_user = input_user

    def Bin(self):
        input_txt = self.input_user
        flag = True
        while flag:
            self.input_user = input_txt
            flag_def_txt = True
            message = "welcome to binary! \n Press Ctrl+C to exit".title()
            print(message)
            while flag_def_txt:
                try:
                    input_txt = input("harchi mikhiy benevis: ".title())
                    for i in input_txt:
                        print(bin(ord(i))[2:].zfill(8))
                except ValueError:
                    print("ERROR!")

                except KeyboardInterrupt:
                    print("\nbye bye!")
                    flag_def_txt = False
                    flag = False
                    break


x = Binary(input_user="")
x.Bin()
# print(bin(ord(i))[2:].zfill(8))

# Programmed by Sina | Python OOP Practice
# https://github.com/sinatpa1717
