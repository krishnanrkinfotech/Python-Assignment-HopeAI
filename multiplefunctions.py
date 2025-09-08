class multifunction():
    def subfields(*argv):
        for i in argv:
            print(i)
    def oddEven():
        num = int(input("Enter a Number:"))
        if(num%2==0):
            print(num,"is Even Number")
            test="Even Number"
        else:
            print(num,"is odd Number")
            test="odd Number"
        return num
    def Elgibile():
        gender = input("Enter a Gender:")
        genders = gender.lower();
        age = int(input("Enter an age:"))
        if(genders == 'male' and  age>=21 or genders =="female" and age>=18):
            print(" Eligible")
        else:
            print("Not Eligible")
    def percentage():
        s1 = int(input("Enter an Subject1:"))
        s2 = int(input("Enter an Subject2:"))
        s3 = int(input("Enter an Subject3:"))
        s4 = int(input("Enter an Subject4:"))
        s5 = int(input("Enter an Subject5:"))
        total = s1+s2+s3+s4+s5
        print("Total:",total)
        percent = total/5.0
        print("Percentage:",percent)
    def triangle():
        height= int(input("Enter an Height:"))
        breadth = int(input("Enter a Breadth:"))
        print ("Area of a Triangle:(height*breadth)/2")
        Area = (height*breadth)/2
        print("Area of a Triangle:",Area)
        height1 = int(input("Enter an Height1:"))
        height2 = int(input("Enter an Height2:"))
        breadth = int(input("Enter an breadth:"))
        print ("Perimeter of a Triangle:height1+height2+breadth")
        Perimeter=height1+height2+breadth
        print("Perimeter of a triangle:",Perimeter)
