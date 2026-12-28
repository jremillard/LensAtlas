# Zoom lens, 18 elements, 16.48 to 48.5 mm, f/2.9

- lens: US10095011B2/table-9
- source: US10095011B2
- example: Table 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 48.5
- f_number: 2.9
- half_field_deg: 42.7 to 16.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 18 elements
and 3 aspheric surfaces. The focal length is 16.48 to 48.5 mm at f/2.9, with a half field of 42.7 to
16.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d22 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.9 | 42.7 | 2.896 | 21.483 | 7.37 | 37.4991 |
| 2 | 28.36 | 2.9 | 27.5 | 16.148 | 8.696 | 3.137 | 51.221779 |
| 3 | 48.5 | 2.9 | 16.9 | 30.786 | 1.1 | 1 | 68.311119 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 469.978 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 136.287 | 4.851 | 1.7725 / 49.6 | element 2 |
| 3 | 552.997 | 0.15 | air |  |
| 4 | 58.14 | 4.925 | 1.7725 / 49.6 | element 3 |
| 5 | 142.356 | d5 | air |  |
| 6 | 72.163 | 0.3 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 49.575 | 1.2 | 1.883 / 40.8 | element 5 |
| 8 | 15.563 | 10.308 | air |  |
| 9 | -38.848 | 1 | 1.883 / 40.8 | element 6 |
| 10 | 56.501 | 0.443 | air |  |
| 11 | 41.314 | 4.976 | 1.65412 / 39.7 | element 7 |
| 12 | -30.538 | 1.744 | air |  |
| 13 | -19.38 | 1 | 1.72916 / 54.7 | element 8 |
| 14 | 107.304 | 3.355 | 1.84666 / 23.8 | element 9 |
| 15 | -46.273 | d15 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | 48.315 | 5.115 | 1.7725 / 49.5 | element 10 |
| 18 | -61.012 | 0.2 | air | asphere |
| 19 | 39.222 | 3.462 | 1.497 / 81.6 | element 11 |
| 20 | 207.889 | 3.036 | air |  |
| 21 | -35.637 | 1.2 | 1.883 / 40.8 | element 12 |
| 22 | 125.679 | d22 | air |  |
| 23 | 35.766 | 6.148 | 1.497 / 81.6 | element 13 |
| 24 | -44.245 | 2.376 | air |  |
| 25 | 470.224 | 2.5 | 1.84666 / 23.8 | element 14 |
| 26 | 60.545 | 0.646 | 1.52972 / 42.7 | element 15 |
| 27 | 418.598 | 2.219 | air | asphere |
| 28 | -61.881 | 1 | 1.90366 / 31.3 | element 16 |
| 29 | 93.037 | 5.645 | 1.497 / 81.6 | element 17 |
| 30 | -36.009 | 1 | air |  |
| 31 | -253.333 | 4.035 | 1.744 / 44.8 | element 18 |
| 32 | -39.917 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.828E-05 | -3.513E-08 | 1.761E-10 | -4.909E-13 | 8.381E-16 |
| 18 | 0 | -1.952E-06 | 1.246E-10 | -1.088E-11 | 5.016E-14 | 0 |
| 27 | 0 | 2.729E-05 | 3.857E-09 | 5.713E-11 | -1.286E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.5 | mm | 0.15 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.7 deg, position 1 | 14.63 | mm | 0.293 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 28.36 | mm | 0.113 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.22 | mm | 0.205 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 27.5 deg, position 2 | 14.69 | mm | 0.294 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68.31 | mm | 0.273 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 16.9 deg, position 3 | 14.8 | mm | 0.296 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
