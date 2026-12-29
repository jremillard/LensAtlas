# Zoom lens, 7 elements, 142.79 to 196 mm, f/5.6

- lens: US5666232A/table-1
- source: US5666232A
- example: Table 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 142.79 to 196
- f_number: 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co. Ltd. from the patent "Three-group zoom lens". It has 7
elements with spherical surfaces only. The focal length is 142.79 to 196 mm at f/5.6. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d15 |
|---|---|---|---|---|---|---|
| 1 | 142.79 | 5.6 | not given | 40 | 3 | 150.34944 |
| 2 | 167.29 | 5.6 | not given | 18.53 | 11.89 | 150.350248 |
| 3 | 196 | 5.6 | not given | 0.21 | 22.3 | 150.355508 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -335.45 | 3 | 1.75582 / 49.4 | element 1 |
| 2 | 90.985 | 9.07 | air |  |
| 3 | 103.395 | 6.97 | 1.805 / 24.75 | element 2 |
| 4 | 228.134 | d4 | air |  |
| 5 | 88.869 | 12 | 1.805 / 47.5 | element 3 |
| 6 | 662.978 | 13.26 | air |  |
| 7 | 91.45 | 2.64 | 1.805 / 24.75 | element 4 |
| 8 | 33.386 | 0.2 | air |  |
| 9 | 33.513 | 12 | 1.62372 / 45.44 | element 5 |
| 10 | -690.075 | d10 | air |  |
| 11 | infinity | 13.28 | air | stop |
| 12 | -57.373 | 1.8 | 1.49116 / 62.86 | element 6 |
| 13 | 136.409 | 3.25 | air |  |
| 14 | -130.991 | 12 | 1.805 / 47.5 | element 7 |
| 15 | -55.681 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 142.79 | mm | 0.571 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 167.29 | mm | 0.669 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 196 | mm | 0.784 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it in the third lens group; it is the plane surface in air.
