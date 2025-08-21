
name = input("Enter name")

q = [
        ["what is the capital of India",("Mumbai", "Delhi","Agra","Pune"),"Delhi"],
        ["what is the vale of 2^10",("1024","99","1000","2000"),"1024"],
        ["what is the national animal of India",("Lion","Tiger","Rabbit","Dog"),"Tiger"],
        ["what is the national bird of India",("Peacock","Hen","Piegon","Parrot"),"Peacock"]]


for n in q:
    print(n[0])
    print(f"1.{n[1][0]}, 2. {n[1][1]}, 3. {n[1][2]}, 4. {n[1][3]} ")
    ans = int(input("Ans : "))
    

    if n[2]== n[1][ans-1]:
        print("correct")
        print("1 mark")

    else:
         print("wrong")
         print("0 mark")
    