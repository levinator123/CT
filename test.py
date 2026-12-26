import matplotlib.pyplot as plt
import numpy as np
import SimpleITK as sitk
from pathlib import Path



scan = sitk.ReadImage("CQ500-CT-20/1.2.276.0.7230010.3.1.3.296485376.1.1521713775.1899042/hu.nrrd")

size = scan.GetSize()
spacing = scan.GetSpacing()
origin = scan.GetOrigin()
direction = scan .GetDirection()

array = sitk.GetArrayFromImage(scan)
#img = sitk.GetImageFromArray(array[250])
plt.imshow(array[2])
plt.show()
# plt.show()
# top =0
# low = 0
# for a in array:
#     for b in a:
#         for c in b:
#             if(c> top):
#                 top =c
#             if(c<low):
#                 low=c
# print(top)
# print(low)

# count = 0
# total = 75497472
# for a in array:
#     for b in a:
#         for c in b:
#             if(np.isnan(c)):
#                 count += 1
# print((count/total) * 100)
print(np.nanmax(array))
print(np.nanmin(array))
nanarray = np.isnan(array)
print((nanarray.sum()/nanarray.size)*100)
