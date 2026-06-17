import urllib.request

url = "https://shivmuratgupta.com/android-chrome-512x512.png"
output_file = "splash.png"

urllib.request.urlretrieve(url, output_file)
print("Downloaded splash image to", output_file)