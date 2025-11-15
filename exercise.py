import numpy as np

# a = np.arange(20).reshape(4, 5)
# print(a)
# row = np.sum(a, axis=1)
# print(row)


a = np.linspace(0, 2*np.pi, 100)
b = np.sin(a)

c = np.where(b > 0.9)

print(b)
print(a[c])
print(b[c])


