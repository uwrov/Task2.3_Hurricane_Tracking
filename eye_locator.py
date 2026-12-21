import matplotlib.pyplot as plt

filename = input("File name of image (path if not in the same dir): ")
img = plt.imread(filename)

fig, ax = plt.subplots(figsize=(12, 8))

ax.imshow(img)
ref_a, ref_b, eye = plt.ginput(3, 0, True) #Currently crashes when stopped early, need to fix later
plt.show()