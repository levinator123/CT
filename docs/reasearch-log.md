## Day [1] — 12/25/26

**Time spent:** 3 hours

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