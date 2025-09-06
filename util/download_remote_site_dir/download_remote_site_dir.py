import pycurl
from io import BytesIO

def downloadRemoteDir():
    print("Begining....")
    BASE_URL = "https://cheikhibrafall.com/khassaide/massalik_ar_fr/images/"
    headers = '''
        --header 'Accept:  text/html' \
        --header 'Accept-Language:  en-US,en;q=0.5' \
        --header 'Connection:  keep-alive' \
        --header 'Upgrade-Insecure-Requests:  1' \
        --header 'Sec-Fetch-Mode:  navigate' \
        --header 'Sec-Fetch-Site:  none' \
        --header 'Sec-Fetch-User:  ?1' \
    '''
    fileName = ""
    
    BASE_CMD = "curl --location"

    # Create a BytesIO object to capture the output
    buffer = BytesIO()
    # Initialize a pycurl object
    c = pycurl.Curl()

    for :
        # Set the URL
        URL = BASE_URL + 
        c.setopt(c.URL, url)    

    
    print("Output text file created")
    print("Done.")


if __name__ == "__main__":
    downloadRemoteDir()