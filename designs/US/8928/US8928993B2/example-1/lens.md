# Zoom lens, 8 elements, 5.06 to 19.43 mm, f/2.04 to 3.06

- lens: US8928993B2/example-1
- source: US8928993B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 19.43
- f_number: 2.04 to 3.06
- half_field_deg: 38.08 to 11.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 3 aspheric surfaces. The focal length is 5.06 to 19.43 mm at f/2.04 to
3.06, with a half field of 38.08 to 11.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 2.04 | 38.08 | 0.3 | 18.49 | 6.09 | 3.23 |
| 2 | 9.82 | 2.46 | 21.695 | 5.3 | 7.68 | 7.23 | 5.63 |
| 3 | 19.43 | 3.06 | 11.115 | 12.29 | 1.44 | 9.66 | 8.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.135 | 2 | 1.497 / 81.54 | element 1 |
| 2 | -102.316 | d2 | air |  |
| 3 | 328.385 | 0.4 | 1.883 / 40.76 | element 2 |
| 4 | 7.29 | 3.1 | air |  |
| 5 | -22.607 | 0.4 | 1.883 / 40.76 | element 3 |
| 6 | 833.87 | 0.2 | air |  |
| 7 | 17.699 | 1.45 | 1.92286 / 18.9 | element 4 |
| 8 | 307.224 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 6.919 | 1.99 | 1.58313 / 59.38 | element 5, asphere |
| 11 | -28.825 | 0.1 | air | asphere |
| 12 | 7.122 | 1.7 | 1.883 / 40.76 | element 6 |
| 13 | 21.541 | 0.4 | 1.8081 / 22.76 | element 7 |
| 14 | 4.206 | d14 | air |  |
| 15 | 10.426 | 1.6 | 1.52542 / 55.78 | element 8, asphere |
| 16 | 90 | d16 | air |  |
| 17 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -3.56614E-04 | -2.66751E-07 | -2.38109E-07 |
| 11 | 0 | 1.04332E-04 | 1.85779E-06 | -1.38006E-07 |
| 15 | 0 | -1.67784E-04 | 7.36083E-07 | 2.38133E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 9.82 | mm | 0.0393 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 19.43 | mm | 0.0777 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
