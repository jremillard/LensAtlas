# Microscope objective, 20 elements, 1.2 mm, NA 0.7

- lens: US6069744A/example-4
- source: US6069744A
- example: Example 4
- type: microscope objective
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.2
- numerical_aperture: 0.7
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscopic objective having a
long working distance". It has 20 elements with spherical surfaces only. The focal length is 1.2 mm,
the numerical aperture on the side of the specimen 0.7. The printed magnification is 150.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.68.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.962 | 0.386 | 1.56384 / 60.67 | element 1, patent surface 31 |
| 2 | 4.2878 | 0.9055 | 1.7552 / 27.51 | element 2, patent surface 30 |
| 3 | -5.0498 | 0.4364 | air | patent surface 29 |
| 4 | -4.8217 | 0.7465 | 1.883 / 40.76 | element 3, patent surface 28 |
| 5 | 3.3995 | 2.0053 | air | patent surface 27 |
| 6 | -7.8718 | 1.5266 | 1.74 / 31.71 | element 4, patent surface 26 |
| 7 | -3.0804 | 1.1003 | 1.6779 / 55.34 | element 5, patent surface 25 |
| 8 | 5.9121 | 1.6779 | 1.80518 / 25.42 | element 6, patent surface 24 |
| 9 | -9.6049 | 1.1847 | air | patent surface 23 |
| 10 | -17.5755 | 1.4415 | 1.6445 / 40.82 | element 7, patent surface 22 |
| 11 | 10.3325 | 1.3405 | air | patent surface 21 |
| 12 | -7.9395 | 0.9458 | 1.7185 / 33.52 | element 8, patent surface 20 |
| 13 | 20.4563 | 3.2331 | 1.43875 / 94.99 | element 9, patent surface 19 |
| 14 | -8.406 | 0.0929 | air | patent surface 18 |
| 15 | 15.4379 | 6.0777 | 1.43875 / 94.99 | element 10, patent surface 17 |
| 16 | -7.8203 | 1.976 | 1.6134 / 43.84 | element 11, patent surface 16 |
| 17 | -12.5961 | 0.302 | air | patent surface 15 |
| 18 | 71.749 | 1.2471 | 1.6134 / 43.84 | element 12, patent surface 14 |
| 19 | 10.7326 | 11.0211 | 1.43875 / 94.99 | element 13, patent surface 13 |
| 20 | -10.7165 | 1.7213 | 1.6134 / 43.84 | element 14, patent surface 12 |
| 21 | -40.1665 | 0.2893 | air | patent surface 11 |
| 22 | 41.5623 | 7.0271 | 1.43875 / 94.99 | element 15, patent surface 10 |
| 23 | -12.4221 | 2.03 | 1.6134 / 43.84 | element 16, patent surface 9 |
| 24 | 21.9151 | 7.0161 | 1.56907 / 71.3 | element 17, patent surface 8 |
| 25 | -32.3803 | 0.2726 | air | patent surface 7 |
| 26 | 42.9409 | 4.1923 | 1.56907 / 71.3 | element 18, patent surface 6 |
| 27 | -51.8287 | 0.2416 | air | patent surface 5 |
| 28 | 18.6951 | 3.6884 | 1.56907 / 71.3 | element 19, patent surface 4 |
| 29 | 100.2156 | 0.1333 | air | patent surface 3 |
| 30 | 10.8342 | 2.7769 | 1.883 / 40.76 | element 20, patent surface 2 |
| 31 | 15.5119 | 9 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2 | mm | 0.051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 9 | mm | 0.036 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 150: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.7 gives an RMS wavefront error of 0.007
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
