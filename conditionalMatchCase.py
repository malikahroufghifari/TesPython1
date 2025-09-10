try:
    print("Harga buku ini 2000")
    status_code = int(input("Masukkan nominal pembayaranmu : "))
    match status_code:
        case 2000:
            print("Success!")
        case 4000:
            print("Kamu mendapat kembalian 2000")
        case 401:
            print("Unauthorized")
        case 402:
            print("Payment Required")
        case 403:
            print("Forbidden")
        case 404:
            print("Not Found")
        case 500:
            print("Internal Server Error")
except:
    print("Please enter a valid status code")
