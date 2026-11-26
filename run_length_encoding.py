text = input("Enter string to compress: ")

if len(text) == 0:
    print("Empty string cannot be compressed.")
else:
    encoded = ""
    count = 1

    for i in range(1, len(text)):
        if text[i] == text[i - 1]:
            count += 1
        else:
            encoded += text[i - 1] + str(count)
            count = 1

    encoded += text[-1] + str(count)

    orig_len = len(text)
    enc_len = len(encoded)

    print("\n----- RUN-LENGTH COMPRESSION REPORT -----")
    print("Original String  :", text)
    print("Encoded String   :", encoded)
    print("Original Length  :", orig_len)
    print("Encoded Length   :", enc_len)

    if enc_len < orig_len:
        savings = ((orig_len - enc_len) / orig_len) * 100
        print(f"Result           : Beneficial (Saved {savings:.2f}% space)")
    else:
        print("Result           : Not Beneficial (Encoded string is not shorter)")
