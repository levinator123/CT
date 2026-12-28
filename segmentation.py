import matplotlib.pyplot as plt
import numpy as np
import SimpleITK as sitk
import scipy.ndimage as nd 
import scipy as sci

#calculates the percent of a number in an array
#for calcualted the amount of a scan is a specific part (bone,air,blood,etc)
def averagePercent(array):
    return (array.sum()/array.size) * 100

scan = sitk.ReadImage("scans/CQ500-CT-20/hu.nrrd")

size = scan.GetSize()
spacing = scan.GetSpacing()
origin = scan.GetOrigin()
direction = scan .GetDirection()

scanArray = sitk.GetArrayFromImage(scan)


mask = np.zeros(scanArray.shape, dtype = np.uint8)

nanMask = np.isnan(scanArray)
mask[nanMask] = 1
nancheck = mask.__eq__(1)


boneMask = np.logical_and(scanArray >= 400, scanArray <= 3000)
mask[boneMask] = 4

airMask = np.logical_and(scanArray >= -1024, scanArray <= -230)
mask[airMask] = 3

#needs to be last of the masks
tissueMask = mask.__eq__(0)
mask[tissueMask] = 2
unclassifiedCheck = mask.__eq__(0)

#average of each part
print(averagePercent(tissueMask))
print(averagePercent(boneMask))
print(averagePercent(airMask))
print(averagePercent(unclassifiedCheck))
print(averagePercent(nancheck))


#display a layer from 0-287
image = plt.imshow(mask[200],vmin = 0.0, vmax= 4.0)
cbar = plt.colorbar(image)
cbar.set_ticks([0,1,2,3,4], labels=["Unclassified", "NAN", "Tissue", "Air", "Bone"])
plt.show()


