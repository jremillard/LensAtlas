# Microscope objective, 17 elements, 1.8 mm, NA 0.55

- lens: US6069744A/example-1
- source: US6069744A
- example: Example 1
- type: microscope objective
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- numerical_aperture: 0.55
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscopic objective having a
long working distance". It has 17 elements with spherical surfaces only. The focal length is 1.8 mm,
the numerical aperture on the side of the specimen 0.55. The printed magnification is 100.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.98.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.1791 | 0.7 | 1.48749 / 70.23 | element 1, patent surface 27 |
| 2 | 9.9448 | 1.7 | 1.78472 / 25.71 | element 2, patent surface 26 |
| 3 | -6.383 | 0.9 | air | patent surface 25 |
| 4 | -5.1252 | 0.7 | 1.51633 / 64.14 | element 3, patent surface 24 |
| 5 | 4.2773 | 3.5361 | air | patent surface 23 |
| 6 | -113.1551 | 0.7 | 1.51633 / 64.14 | element 4, patent surface 22 |
| 7 | 11.1868 | 4.1064 | air | patent surface 21 |
| 8 | -5.2801 | 1 | 1.883 / 40.78 | element 5, patent surface 20 |
| 9 | 75.0219 | 3.5 | 1.78472 / 25.71 | element 6, patent surface 19 |
| 10 | -6.2021 | 0.45 | air | patent surface 18 |
| 11 | -56.6577 | 1.05 | 1.72047 / 34.71 | element 7, patent surface 17 |
| 12 | 9.9876 | 6.3 | 1.43875 / 94.99 | element 8, patent surface 16 |
| 13 | -6.7174 | 1.45 | 1.74 / 31.71 | element 9, patent surface 15 |
| 14 | infinity | 0.5998 | air | patent surface 14 |
| 15 | 40.5665 | 4.5 | 1.497 / 81.54 | element 10, patent surface 13 |
| 16 | -14.2789 | 0.1992 | air | patent surface 12 |
| 17 | -66.5977 | 1.9 | 1.65412 / 39.69 | element 11, patent surface 11 |
| 18 | 22.0208 | 5.2 | 1.43875 / 94.97 | element 12, patent surface 10 |
| 19 | -23.3616 | 0.1998 | air | patent surface 9 |
| 20 | 26.8974 | 7.25 | 1.43875 / 94.97 | element 13, patent surface 8 |
| 21 | -16.3184 | 2.5 | 1.6134 / 43.84 | element 14, patent surface 7 |
| 22 | 24.2497 | 7.6 | 1.43875 / 94.97 | element 15, patent surface 6 |
| 23 | -25.9655 | 0.1925 | air | patent surface 5 |
| 24 | 40.3819 | 2.9 | 1.883 / 40.78 | element 16, patent surface 4 |
| 25 | infinity | 0.2 | air | patent surface 3 |
| 26 | 15.8686 | 3.75 | 1.883 / 40.78 | element 17, patent surface 2 |
| 27 | 32.7306 | 15.65 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 15.65 | mm | 0.0626 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 100: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.55 gives an RMS wavefront error of 0.006
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
