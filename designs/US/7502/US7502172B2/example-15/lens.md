# Zoom lens, 9 elements, 6.5 to 18.54 mm, f/3.17 to 5.9

- lens: US7502172B2/example-15
- source: US7502172B2
- example: Example 15, TABLE-US-00043 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 18.54
- f_number: 3.17 to 5.9
- half_field_deg: 30.32 to 10.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and image taking apparatus
using the same". It has 9 elements and 5 aspheric surfaces. The focal length is 6.5 to 18.54 mm at
f/3.17 to 5.9, with a half field of 30.32 to 10.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 6.5 | 3.17 | 30.325 | 12.75 | 2.4 | 2.5 |
| 2 | 10.93 | 4.2 | 17.595 | 6.03 | 6.36 | 2.31 |
| 3 | 18.54 | 5.9 | 10.62 | 1.5 | 12.39 | 2.67 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.535 | 0.92 | 1.52542 / 55.78 | element 1, asphere |
| 2 | 44.496 | d2 | air | asphere |
| 3 | 5.974 | 1.43 | 1.8061 / 40.92 | element 2, asphere |
| 4 | -9.711 | 0.01 | 1.56384 / 60.67 | element 3 |
| 5 | -9.711 | 0.95 | 1.51633 / 64.14 | element 4 |
| 6 | -21.069 | 0.1 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | 14.326 | 1.13 | 1.788 / 47.37 | element 5 |
| 9 | -14.326 | 0.01 | 1.56384 / 60.67 | element 6 |
| 10 | -14.326 | 0.5 | 1.80518 / 25.42 | element 7 |
| 11 | 3.669 | d11 | air |  |
| 12 | 61.202 | 2.31 | 1.52542 / 55.78 | element 8 |
| 13 | -8.645 | d13 | air | asphere |
| 14 | -41.658 | 1 | 1.52542 / 55.78 | element 9, asphere |
| 15 | -14.56 | 0.13 | air |  |
| 16 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.2 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.739 | -2.42892E-05 | 5.931E-06 | 1.06044E-07 | -7.34218E-09 |
| 2 | -286.654 | 4.03482E-04 | -9.96697E-06 | 1.21655E-06 | -3.75453E-08 |
| 3 | -0.361 | -7.83563E-04 | -3.53928E-05 | 0 | 0 |
| 13 | -5.933 | -8.36717E-04 | -3.42841E-05 | 2.37781E-06 | -4.11212E-08 |
| 14 | -418.964 | -2.41451E-03 | -1.13925E-05 | 2.20868E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.051 | printed | TABLE-US-00043 or the text next to it |
| f_2 | focal length | position 2 | 10.93 | mm | 0.0437 | printed | TABLE-US-00043 or the text next to it |
| f_3 | focal length | position 3 | 18.54 | mm | 0.0742 | printed | TABLE-US-00043 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
