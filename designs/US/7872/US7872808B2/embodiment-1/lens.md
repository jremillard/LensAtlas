# Zoom lens, 8 elements, 5.25 to 35.17 mm, f/2.76 to 5.6

- lens: US7872808B2/embodiment-1
- source: US7872808B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.25 to 35.17
- f_number: 2.76 to 5.6
- half_field_deg: 36.4 to 6.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including the
same". It has 8 elements and 9 aspheric surfaces. The focal length is 5.25 to 35.17 mm at f/2.76 to
5.6, with a half field of 36.4 to 6.28 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.25 | 2.76 | 36.4 | 0.66 | 23.28 | 7.86 | 1.37 | 2.104471 |
| 2 | 15.61 | 3.89 | 13.92 | 10.03 | 7.27 | 12.9 | 4.28 | 2.118408 |
| 3 | 35.17 | 5.6 | 6.28 | 18.4 | 2.54 | 24.2 | 4.52 | 2.15709 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.261 | 2.42 | 1.8352 / 53 | element 1 |
| 2 | -40.168 | 0.05 | 1.62524 / 25.2 | element 2 |
| 3 | -66.755 | d3 | air | asphere |
| 4 | -192.436 | 0.7 | 1.975 / 39.5 | element 3, asphere |
| 5 | 6.655 | 1.72 | air | asphere |
| 6 | 10.564 | 1.76 | 2.14352 / 17.8 | element 4, asphere |
| 7 | 18.246 | d7 | air | asphere |
| 8 | infinity | -0.6 | air | stop |
| 9 | 5.875 | 1.74 | 1.58313 / 59.4 | element 5, asphere |
| 10 | -36.068 | 0.1 | air | asphere |
| 11 | 4.896 | 1.03 | 1.497 / 81.5 | element 6 |
| 12 | 7.344 | 0.5 | 1.84666 / 23.8 | element 7 |
| 13 | 3.659 | d13 | air |  |
| 14 | 13.943 | 1.6 | 1.864 / 40.6 | element 8, asphere |
| 15 | 51.943 | d15 | air | asphere |
| 16 | infinity | 1 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -14.8383 | 2.56363E-07 | -1.672E-08 | 2.50981E-10 | -1.54032E-12 |
| 4 | 0 | 4.01501E-05 | -9.08851E-07 | -3.68035E-09 | 5.08614E-12 |
| 5 | -0.105492 | -3.1436E-04 | 7.05223E-06 | 3.60471E-08 | -7.80864E-09 |
| 6 | 0 | -3.72937E-04 | 5.73585E-06 | 5.14023E-08 | -1.63039E-09 |
| 7 | 0 | -3.3284E-04 | 2.2048E-06 | 7.67983E-08 | -1.71934E-09 |
| 9 | 0.3425 | -6.0299E-04 | -1.32764E-05 | -5.92384E-07 | 0 |
| 10 | -16.2065 | 1.69106E-04 | -1.38644E-06 | 0 | 0 |
| 14 | -6.01479 | -3.26847E-04 | -2.91859E-06 | -1.2131E-08 | -2.71496E-09 |
| 15 | 0 | -7.20398E-04 | 2.24396E-06 | -1.2451E-08 | -2.64574E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.25 | mm | 0.021 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 15.61 | mm | 0.0624 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 35.17 | mm | 0.141 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
