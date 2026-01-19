

def read_file(path):
    with open(path,encoding="utf-8") as f:
        return f.read()
def clean_txt(t):
    cleaned = t.lower().split()
    return cleaned
                      
def txtAnalyzer(t):
    words=clean_txt(t)
    tot_chars=len(t)
    vowels=set("aeiou")
    vowels_count = sum(1 for i in t.lower() if i in vowels)

    palindrome = [w for w in words if len(w)>2 and w==w[::-1] ]
    sentences = sum(t.count(x) for x in "!.,?" )

    return {"Total Characters":tot_chars,
            "Count of vowels " : vowels_count,
            "palindrome":palindrome,
            "sentences":sentences}   
def main():
    choices = input("1.File , 2. Text ")
    if choices == "1":
         path = input("filepath :")
         text = read_file(path)

    elif choices == "2":
        text = "nilesh nath"
    else:
        print("Invalid choice!")
        return   
    output=txtAnalyzer(text)
    print(output)

    

if __name__ == "__main__":
    main()