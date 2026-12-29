# Microscope objective, 20 elements, 0.72 mm, NA 0.8

- lens: US6069744A/example-3
- source: US6069744A
- example: Example 3
- type: microscope objective
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.72
- numerical_aperture: 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscopic objective having a
long working distance". It has 20 elements with spherical surfaces only. The focal length is 0.72
mm, the numerical aperture on the side of the specimen 0.8. The printed magnification is 250.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.152.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.2382 | 0.6747 | 1.6779 / 55.34 | element 1, patent surface 31 |
| 2 | 2.707 | 1.186 | 1.60342 / 38.03 | element 2, patent surface 30 |
| 3 | -2.7758 | 0.4526 | air | patent surface 29 |
| 4 | -3.884 | 0.9608 | 1.883 / 40.76 | element 3, patent surface 28 |
| 5 | 3.1922 | 1.8576 | air | patent surface 27 |
| 6 | -5.6395 | 1.4631 | 1.74 / 31.71 | element 4, patent surface 26 |
| 7 | -2.223 | 0.9701 | 1.6779 / 55.34 | element 5, patent surface 25 |
| 8 | 11.568 | 1.4142 | 1.80518 / 25.42 | element 6, patent surface 24 |
| 9 | -6.0551 | 3.1932 | air | patent surface 23 |
| 10 | -16.367 | 1.2828 | 1.6445 / 40.82 | element 7, patent surface 22 |
| 11 | 10.6834 | 1.4988 | air | patent surface 21 |
| 12 | -12.3214 | 0.9859 | 1.7185 / 33.52 | element 8, patent surface 20 |
| 13 | 18.3504 | 3.4847 | 1.43875 / 94.99 | element 9, patent surface 19 |
| 14 | -9.1196 | 0.2174 | air | patent surface 18 |
| 15 | 16.8186 | 6.0075 | 1.43875 / 94.99 | element 10, patent surface 17 |
| 16 | -10.2358 | 2.6912 | 1.6134 / 43.84 | element 11, patent surface 16 |
| 17 | -16.8332 | 0.2005 | air | patent surface 15 |
| 18 | 66.1818 | 1.1777 | 1.6134 / 43.84 | element 12, patent surface 14 |
| 19 | 12.6854 | 10.971 | 1.43875 / 94.99 | element 13, patent surface 13 |
| 20 | -10.0304 | 1.6557 | 1.6134 / 43.84 | element 14, patent surface 12 |
| 21 | -28.0652 | 0.3368 | air | patent surface 11 |
| 22 | 30.3386 | 5.9468 | 1.43875 / 94.99 | element 15, patent surface 10 |
| 23 | -20.4975 | 1.9449 | 1.6134 / 43.84 | element 16, patent surface 9 |
| 24 | 21.7432 | 6.9297 | 1.43875 / 94.99 | element 17, patent surface 8 |
| 25 | -23.7183 | 0.1788 | air | patent surface 7 |
| 26 | 27.5994 | 3.9778 | 1.56907 / 71.3 | element 18, patent surface 6 |
| 27 | -158.2936 | 0.24 | air | patent surface 5 |
| 28 | 13.6085 | 3.5646 | 1.56907 / 71.3 | element 19, patent surface 4 |
| 29 | 27.4726 | 0.3481 | air | patent surface 3 |
| 30 | 8.9845 | 2.9917 | 1.883 / 40.76 | element 20, patent surface 2 |
| 31 | 13.5691 | 6 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.72 | mm | 0.0051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 6 | mm | 0.024 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 250: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.8 gives an RMS wavefront error of 0.045
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
