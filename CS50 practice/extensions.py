filename = input("File name: ").strip().lower()

match filename:
    case filename if filename.endswith(".gif"):
        print("image/gif")
    case filename if filename.endswith(".jpg") or filename.endswith(".jpeg"):
        print("image/jpeg")
    case filename if filename.endswith(".pdf"):
        print("application/pdf")
    case filename if filename.endswith(".png"):
        print("image/png")
    case filename if filename.endswith(".zip"):
        print("application/zip")
    case filename if filename.endswith(".txt"):
        print("text/plain")

    case _:
        print("application/octet-stream")


