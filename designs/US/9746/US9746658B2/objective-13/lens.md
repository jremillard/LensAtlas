# Microscope objective, 18 elements, 9 mm, NA 0.95

- lens: US9746658B2/objective-13
- source: US9746658B2
- example: Objective 13
- type: microscope objective
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- numerical_aperture: 0.95
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Objective for microscope". It has 18
elements with spherical surfaces only. The focal length is 9 mm, the numerical aperture on the side
of the specimen 0.95. The printed magnification is 20.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 17.1.
- Field: image heights up to 0.75.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 255.7418 | 1.965 | 1.63775 / 42.41 | element 1, patent surface 32 |
| 2 | -59.1028 | 1.1 | 1.497 / 81.54 | element 2, patent surface 31 |
| 3 | 25.0136 | 5.126 | air | patent surface 30 |
| 4 | -349.2902 | 1.1 | 1.497 / 81.54 | element 3, patent surface 29 |
| 5 | 35.6037 | 27.324 | air | patent surface 28 |
| 6 | 126.7311 | 3.59 | 1.63775 / 42.41 | element 4, patent surface 27 |
| 7 | -131.0728 | 0.1 | air | patent surface 26 |
| 8 | 28.8606 | 6.936 | 1.738 / 32.26 | element 5, patent surface 25 |
| 9 | 115.6031 | 0.88 | 1.48749 / 70.23 | element 6, patent surface 24 |
| 10 | 22.2976 | 9.25 | air | patent surface 23 |
| 11 | -111.6317 | 1.1 | 1.673 / 38.15 | element 7, patent surface 22 |
| 12 | 105.6549 | 1.358 | air | patent surface 21 |
| 13 | 180.4116 | 11.427 | 1.43875 / 94.93 | element 8, patent surface 20 |
| 14 | -20.7309 | 1.1 | 1.63775 / 42.41 | element 9, patent surface 19 |
| 15 | -49.8507 | 0.22 | air | patent surface 18 |
| 16 | 73.4579 | 16.663 | 1.43875 / 94.93 | element 10, patent surface 17 |
| 17 | -22.3467 | 1.43 | 1.63775 / 42.41 | element 11, patent surface 16 |
| 18 | -54.2247 | 0.11 | air | patent surface 15 |
| 19 | 43.0265 | 11.13 | 1.43875 / 94.93 | element 12, patent surface 14 |
| 20 | -89.2116 | 1.65 | 1.63775 / 42.41 | element 13, patent surface 13 |
| 21 | 33.2088 | 16.297 | 1.43875 / 94.93 | element 14, patent surface 12 |
| 22 | -43.0902 | 0.11 | air | patent surface 11 |
| 23 | 38.6719 | 3.752 | 1.497 / 81.54 | element 15, patent surface 10 |
| 24 | 74.2737 | 0.11 | air | patent surface 9 |
| 25 | 19.065 | 5.582 | 1.603 / 65.44 | element 16, patent surface 8 |
| 26 | 23.8656 | 0.11 | air | patent surface 7 |
| 27 | 17.8874 | 4.866 | 1.603 / 65.44 | element 17, patent surface 6 |
| 28 | 25.0446 | 1.191 | air | patent surface 5 |
| 29 | 18.6447 | 10.924 | 1.883 / 40.76 | element 18, patent surface 4 |
| 30 | 13.0828 | 2.027 | air | patent surface 3 |
| 31 | infinity | 0.15 | 1.521 / 56.02 | patent surface 2 |
| 32 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.036 | printed | table or the text next to it |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.95 gives an RMS wavefront error of 0.012
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints a field number of 30 and a magnification of 20.
