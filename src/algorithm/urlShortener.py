import pyshorteners

def main():
    s = pyshorteners.Shortener()
    long_url = "https://example.com"

    short_url = s.tinyurl.short(long_url)
    print(short_url)

if __name__ == '__main__':
    main()

