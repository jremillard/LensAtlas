# Microscope objective, 13 elements, 20 mm, NA 0.8

- lens: US12710633B2/table-4
- source: US12710633B2
- example: Table 4
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20
- numerical_aperture: 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Microscope objective lens, microscope
device, and microscope optical system". It has 13 elements with spherical surfaces only. The focal
length is 20 mm, the numerical aperture on the side of the specimen 0.8. The printed magnification
is 10.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 32.
- Field: image heights up to 1.25.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.238 | 5.52 | 1.8503 / 32.35 | element 1, patent surface 21 |
| 2 | 84.972 | 1.76 | air | patent surface 20 |
| 3 | 34.136 | 3.95 | 1.4875 / 70.31 | element 2, patent surface 19 |
| 4 | -198.283 | 1.9 | 1.673 / 38.26 | element 3, patent surface 18 |
| 5 | 15.554 | 8.88 | air | patent surface 17 |
| 6 | -18.717 | 3.3 | 1.6127 / 44.46 | element 4, patent surface 16 |
| 7 | 613.951 | 5 | 1.5932 / 67.9 | element 5, patent surface 15 |
| 8 | -33.912 | 0.8 | air | patent surface 14 |
| 9 | -35.211 | 1.9 | 1.553 / 55.07 | element 6, patent surface 13 |
| 10 | 30.538 | 9.67 | 1.4343 / 95.02 | element 7, patent surface 12 |
| 11 | -27.884 | 0.5 | air | patent surface 11 |
| 12 | 44.014 | 8 | 1.4978 / 82.57 | element 8, patent surface 10 |
| 13 | -77.838 | 0.5 | air | patent surface 9 |
| 14 | 24.935 | 10.04 | 1.4343 / 95.02 | element 9, patent surface 8 |
| 15 | -505.411 | 3.13 | 1.553 / 55.07 | element 10, patent surface 7 |
| 16 | 13.531 | 6.93 | 1.456 / 91.36 | element 11, patent surface 6 |
| 17 | 437.617 | 0.2 | air | patent surface 5 |
| 18 | 12.62 | 9.45 | 1.5932 / 67.9 | element 12, patent surface 4 |
| 19 | 50.864 | 0.2 | air | patent surface 3 |
| 20 | 21.308 | 6.84 | 1.7283 / 28.38 | element 13, patent surface 2 |
| 21 | 9.267 | 1.22 | air | patent surface 1 |
| 22 | infinity | 0.17 | 1.52 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.01 | printed | printed distance to the object plane |
| fg1 | focal length of lens group 1 of the patent, surfaces 9 to 21 |  | 15.26 | mm | 0.122 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 1 to 8 |  | -184.75 | mm | 1.48 | printed | text or table, f2 or fG2 |

## Printed but not compared

- Magnification 10: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent shows the coma up to an image height of 12.5 at a magnification of 10.
