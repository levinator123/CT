## Development Session [1] — [12/25/26]

**Time spent:** [3 hours]

### Objectives
- [X] Understand the basics of the project and what would be required to code 
- [X] Learn about the different libraries and tools that can be used for this
- [X] Make very simple test code that is only using the tools to simply load in a ct scan and get some information from it
- [X] learned about numpy vectorization to save on time instead of using loops 

### Work Completed
- Reasearched project and tools needed
- imported the ct scan using simpleITK and displayed it using matplotlib
- calculated the highests and lowest HU value as well as the percent of the scan that is nan

### Results and Observations
| Measurement | Result |
|---|---:|
| Image dimensions (X, Y, Z) | 512 × 512 × 288 |
| Minimum HU | -1024 |
| Maximum HU | 3071 |
| NaN percentage | 21.27% |

### Problems Encountered

#### Problem 1
- **Problem:** could not get the scan to display using matlib
- **Cause:** I was trying to display a 3d image when it could only take a 2d one
- **Solution:** I converted the 3d scan from simpleIDK into a numpy array and then displayed a single slice of the 3d image

#### Problem 2
- **Problem:** I could not get the image to display once I got it loaded
- **Cause:** I was only storing the image and setting it up but not actually displaying it
- **Solution:** I ran the show() command

#### Problem 3
- **Problem:** my origonal method to calculate the max, min, and percent of nan was slow and inefficent 
- **Cause:** I was using multiple loops to go through the array
- **Solution:** I used the built in numpy functions that use vectorization to look the the entire array at once which saves on time and is more efficent

### What I Learned
- how CT scans work and how they are displayed
- how to load a CT scan into code
- how to convert a CT scan into a numpy array
- how to use a numpy array and display it as a image for testing purposes
- how to search through numpy arrays more efficently

### Next Steps
- [ ] research HU ranges for different tissues
- [ ] learn about intensity thresholding
- [ ] begin developing a segmentation algorithm
---


## Development Session [2] — [12/28/26]

**Version:** V0.1

**Milestone:** [V0.1 of Segmentation]

**Status:** Completed

**Time spent:** [2.5 hours]

### Objectives
- [x] Create a separate classification array while preserving the original CT data.
- [x] Classify NaN voxels separately from unclassified voxels.
- [x] Learn how to use Boolean indexing and combine Boolean masks in NumPy.
- [x] Implement vectorized HU-based classification for air, bone, and soft tissue candidates.
- [x] Calculate the percentage of voxels assigned to each classification.
- [x] Display a color-coded slice of the segmentation using Matplotlib.
- [x] Implement a labeled colorbar with consistent colors across slices.
- [x] Make the classification array dimensions dynamic.
- [x] Optimize the classification array's memory usage.
- [x] Perform basic software verification.

### Implimentation Notes
- The main way that the masks is currently made is by checking bwetweeen two HU values and saying that between that is bone or air or whatever is that HU range
- For the display right now it is displaying a singular slice within the 288 that can be selected in the code
- The current segmentation code is in segmentation.py test.py remains a file that was used for initial testing and possible future testing if needed

### Results and Observations

#### V0.1 Voxel Classification Results

**Scan ID:** CQ500-CT20

| Classification | Percentage of Total Volume |
|---|---:|
| Unclassified | 20.46558% |
| NaN | 21.27533% |
| Soft Tissue Candidate | 5.51605% |
| Air Candidate | 49.04584% |
| Bone Candidate | 3.69721% |
| **Total** | **100.00000%** |

### Problems Encountered

#### Problem 1
- **Problem:** Determining how to apply a specific state to the mask array by viewing a seperate boolean array
- **Cause:** Lack of information on numpy
- **Solution:** used numpy boolean indexing logs to learn a way to assian value or edit a already existing value

#### Problem 2
- **Problem:** Was unsure of how to go about looking through the entire array and checking for specific HU values
- **Cause:** Was not familar enough with numpy, specifically vectorization and the different commands that numpy has to use it
- **Solution:** Learned about the logical_and function which takes two conditions and generates a new array of booleans with identical size with true being anything that has both conditions as true(similar to a if statment with for loops how I origonally did this but it is much more efficent)

### What I Learned
- A lot more about numpy as a whole and the way the functions work and the thought process behind how to maniuplate the numpy arrays.
- How to take my already existing knowledge from java and previous coding and apply it to this especially the way numpy works as it is starting to remind me more and more of previous coding so it is getting easier to think about solutions using it instead of past experiences.

### Limitations and Remaining Issues
- Currently segmentation is not very acuarate as it is just checking between different HU values so if there is any overlap between HU values it will have trouble determining what it is
- The viewing system is currently hard coded so if you want to see a different layer of the scan you need to end the program change the code and run it again. plan to implement some kind of slider to change layers without changing code.

### Next Steps
- [ ] Begin development of segmentation V0.2.
- [ ] Learn how connected component analysis works.
- [ ] Identify and visualize individual connected regions within an existing classification.
- [ ] Learn and experiment with basic seed-based segmentation.
- [ ] Compare the capabilities and limitations of connected component analysis and seed-based segmentation.
- [ ] Prepare for anatomical refinement in V0.3.

---