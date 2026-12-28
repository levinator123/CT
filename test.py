import matplotlib.pyplot as plt
import numpy as np
import SimpleITK as sitk
from pathlib import Path

def averagePercent(array):
    return (array.sum()/array.size) * 100

scan = sitk.ReadImage("CQ500-CT-20/1.2.276.0.7230010.3.1.3.296485376.1.1521713775.1899042/hu.nrrd")

size = scan.GetSize()
spacing = scan.GetSpacing()
origin = scan.GetOrigin()
direction = scan .GetDirection()

scanArray = sitk.GetArrayFromImage(scan)
#img = sitk.GetImageFromArray(array[250])
# plt.imshow(array[2])
# plt.show()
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



# print(np.nanmax(array))
# print(np.nanmin(array))
# nanarray = np.isnan(array)
# print((nanarray.sum()/nanarray.size)*100)

mask = np.zeros(scanArray.shape)
nanMask = np.isnan(scanArray)
mask[nanMask] = 1
nancheck = mask.__eq__(1)
# print((nancheck.sum()/nancheck.size) * 100)
tissueMask = np.logical_and(scanArray >= 40, scanArray <= 80)
mask[tissueMask] = 2
boneMask = np.logical_and(scanArray >= 400, scanArray <= 3000)
mask[boneMask] = 4
airMask = np.logical_and(scanArray >= -1024, scanArray <= -230)
mask[airMask] = 3

unclassifiedCheck = mask.__eq__(0)
#average of each part
print(averagePercent(tissueMask))
print(averagePercent(boneMask))
print(averagePercent(airMask))
print(averagePercent(unclassifiedCheck))
print(averagePercent(nancheck))




#display a layer from 0-287

image = plt.imshow(mask[50],vmin = 0.0, vmax= 4.0)
cbar = plt.colorbar(image)
cbar.set_ticks([0,1,2,3,4], labels=["Unclassified", "NAN", "Tissue", "Air", "Bone"])
plt.show()


