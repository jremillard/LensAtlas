# Zoom lens, 13 elements, 5.17 to 18.2 mm, f/3.63 to 5.04

- lens: US8411361B2/example-3
- source: US8411361B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.17 to 18.2
- f_number: 3.63 to 5.04
- half_field_deg: 39.88 to 12.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, and optical apparatus and method for
forming an image of an object using the zoom lens". It has 13 elements and 5 aspheric surfaces. The
focal length is 5.17 to 18.2 mm at f/3.63 to 5.04, with a half field of 39.88 to 12.32 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d14 | d19 | d22 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.17 | 3.63 | 39.88 | 0.8 | 6.5431 | 0.2872 | 7.0787 | 4.6779 | 0.602555 |
| 2 | 12.5387 | 4.18 | 17.725 | 5.1318 | 1.95 | 0.5486 | 3.0106 | 8.7456 | 0.604737 |
| 3 | 18.2 | 5.04 | 12.32 | 6.2305 | 1.2 | 0.1999 | 1 | 10.7556 | 0.607278 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.4293 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 9.6002 | 0.8 | air |  |
| 3 | 12.2387 | 2.07 | 1.48749 / 70.23 | element 2 |
| 4 | 46.9835 | 0.6 | air |  |
| 5 | infinity | 8 | 2.00069 / 25.46 |  |
| 6 | infinity | 0.2 | air |  |
| 7 | 14.7058 | 2.31 | 1.76802 / 49.24 | element 3, asphere |
| 8 | -17.3539 | d8 | air | asphere |
| 9 | -43.1345 | 0.8 | 1.77377 / 47.17 | element 4 |
| 10 | 5.4668 | 1.08 | air | asphere |
| 11 | -27.7417 | 0.8 | 1.804 / 46.57 | element 5 |
| 12 | 5 | 1.1 | 2.00069 / 25.46 | element 6 |
| 13 | 18.4084 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 7.4404 | 1.4 | 1.58313 / 59.46 | element 7, asphere |
| 16 | -40.7751 | 0.2 | air |  |
| 17 | 6.5502 | 1.43 | 1.69895 / 30.13 | element 8 |
| 18 | -12.1745 | 0.8 | 1.90366 / 31.31 | element 9 |
| 19 | 6.0889 | d19 | air |  |
| 20 | 12.0526 | 3 | 1.59201 / 67.05 | element 10, asphere |
| 21 | -5.7161 | 0.8 | 1.94594 / 17.98 | element 11 |
| 22 | -8.4537 | d22 | air |  |
| 23 | 30.5102 | 1.44 | 1.497 / 81.54 | element 12 |
| 24 | -7.667 | 0.8 | 1.883 / 40.76 | element 13 |
| 25 | -597.2878 | 2.43 | air |  |
| 26 | infinity | 0.65 | 1.54437 / 70.51 |  |
| 27 | infinity | 1.5 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 3.5892 | -2.4132E-04 | -6.2762E-07 | -5.2322E-10 | -1.9329E-09 |
| 8 | -9.9672 | -2.1107E-04 | 5.7745E-06 | -1.2164E-07 | 9.9942E-10 |
| 10 | -7.3099 | 5.0196E-03 | -3.6752E-04 | 2.0484E-05 | -4.1136E-07 |
| 15 | 0.0268 | -2.9219E-04 | -3.137E-06 | -7.4243E-07 | 1.1479E-07 |
| 20 | -10 | 2.5999E-04 | -5.9107E-06 | -2.5634E-07 | 1.0806E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.17 | mm | 0.0207 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5992 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.88 deg, position 1 | 4.05 | mm | 0.081 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 12.5387 | mm | 0.0502 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5996 | mm | 0.00627 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.725 deg, position 2 | 4.05 | mm | 0.081 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 18.2 | mm | 0.0728 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6003 | mm | 0.0091 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.32 deg, position 3 | 4.05 | mm | 0.081 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
