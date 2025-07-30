from os import getcwd
import numpy
import requests
r = requests.get("https://api.github.com")

print(r.status_code)


print(numpy.ceil(1.2))

print(numpy.ceil(1.933))

print(numpy.floor(1.2))

print(getcwd())
