# Zoom lens, 12 elements, 3.33 to 31.62 mm

- lens: US7215485B2/example-1
- source: US7215485B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.33 to 31.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens for image capturing element". It
has 12 elements and 4 aspheric surfaces. The focal length is 3.33 to 31.62 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d11 | d13 | d19 | d26 |
|---|---|---|---|---|---|---|
| 1 | 3.33 | 0.6 | 18.77 | 7.88 | 0.75 | 1.18574 |
| 2 | 10.26 | 11.04 | 8.33 | 5.87 | 2.76 | 1.19905 |
| 3 | 31.62 | 17.37 | 2 | 6.16 | 2.47 | 1.1978 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.800 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 23.129 | 5.4 | 1.49700 / 81.6 | element 2 |
| 3 | -163.000 | 0.2 | air |  |
| 4 | 20.034 | 2.9 | 1.72916 / 54.7 | element 3 |
| 5 | 54.780 | d5 | air |  |
| 6 | 48.107 | 0.5 | 1.88300 / 40.8 | element 4 |
| 7 | 5.604 | 3.2 | air |  |
| 8 | -7.391 | 0.05 | 1.51313 / 53.1 | element 5, asphere |
| 9 | -7.776 | 0.75 | 1.69680 / 55.5 | element 6 |
| 10 | 12.152 | 1.6 | 1.84666 / 23.8 | element 7 |
| 11 | -21.786 | d11 | air |  |
| 12 | 27.563 | 1.7 | 1.68893 / 31.1 | element 8, asphere |
| 13 | -80.000 | d13 | air | asphere |
| 14 | -12.843 | 0.86 | 1.84666 / 23.8 | element 9 |
| 15 | 28.447 | 1.8 | 1.69680 / 55.5 | element 10 |
| 16 | -13.650 | 0.2 | air |  |
| 17 | 13.190 | 0.05 | 1.51313 / 53.1 | element 11, asphere |
| 18 | 12.758 | 2.75 | 1.58313 / 59.4 | element 12 |
| 19 | -12.758 | d19 | air |  |
| 20 | infinity | 0.2 | 1.54880 / 67.0 | prism, filter or cover glass |
| 21 | infinity | 0.75 | 1.51633 / 64.1 | prism, filter or cover glass |
| 22 | infinity | 0.45 | air |  |
| 23 | infinity | 13.3 | 1.51633 / 64.1 | prism, filter or cover glass |
| 24 | infinity | 0.45 | air |  |
| 25 | infinity | 0.7 | 1.51633 / 64.1 | prism, filter or cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -0.58731 | 2.8703E-06 | 4.9911E-05 | -1.3085E-05 | 1.2928E-06 | -4.7637E-08 |
| 12 | 0 | -5.8227E-04 | 3.68E-05 | -3.0895E-06 | 1.0128E-07 | 3.78E-09 |
| 13 | 0 | -6.1004E-04 | 5.175E-05 | -4.6951E-06 | 2.121E-07 | 0 |
| 17 | -1.5124 | -2.5472E-04 | 2.5912E-06 | -9.8164E-08 | 1.9181E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.33 | mm | 0.0133 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.26 | mm | 0.041 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 31.62 | mm | 0.126 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
- The stop is not in the table: the text puts it on the object side of the third lens group and
  prints no distance. The first surface of that group is used here.
