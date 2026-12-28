# Wide-angle lens, 16 elements, 7.14 mm, f/2.89

- lens: US10768396B2/example-6
- source: US10768396B2
- example: Example 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.14
- f_number: 2.89
- half_field_deg: 58.58
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using
the same". It has 16 elements and 8 aspheric surfaces. The focal length is 7.14 mm at f/2.89, with a
half field of 58.58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.575 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.952 | 2.3 | 1.816 / 46.62 | element 1 |
| 2 | 24.01 | 4.81 | air |  |
| 3 | 27.936 | 2.3 | 1.7432 / 49.34 | element 2, asphere |
| 4 | 12.194 | 11.4 | air | asphere |
| 5 | -212.728 | 1.4 | 1.55332 / 71.68 | element 3 |
| 6 | 23.563 | 3.56 | air |  |
| 7 | 44.932 | 4.6 | 2.0033 / 28.27 | element 4 |
| 8 | -127.953 | 1.74 | air |  |
| 9 | -44.303 | 1.4 | 1.497 / 81.61 | element 5 |
| 10 | 85.783 | 25.31 | air |  |
| 11 | 49.119 | 2.4 | 1.80139 / 45.45 | element 6, asphere |
| 12 | -39.162 | 3.08 | air | asphere |
| 13 | -42.17 | 0.8 | 2.0033 / 28.27 | element 7 |
| 14 | 452.639 | 6.46 | air |  |
| 15 | 24.701 | 1.8 | 1.6935 / 53.2 | element 8 |
| 16 | 138.787 | 2.78 | air |  |
| 17 | infinity | 1.5 | air | stop |
| 18 | -836.911 | 2.2 | 1.59282 / 68.63 | element 9 |
| 19 | -21.651 | 0.7 | air |  |
| 20 | -20.047 | 0.84 | 1.83481 / 42.71 | element 10 |
| 21 | -42.325 | 1.59 | air |  |
| 22 | 37.553 | 0.81 | 1.883 / 40.76 | element 11 |
| 23 | 14.074 | 3.1 | 1.437 / 95.1 | element 12 |
| 24 | -34.252 | 0.84 | 1.8061 / 40.92 | element 13 |
| 25 | -56.091 | 0.4 | air |  |
| 26 | 66.181 | 1.59 | 1.497 / 81.61 | element 14 |
| 27 | -47.423 | 2.43 | air |  |
| 28 | -11.044 | 1.19 | 1.62263 / 58.16 | element 15, asphere |
| 29 | -51.66 | 0.4 | air | asphere |
| 30 | 146.759 | 4.7 | 1.59201 / 67.02 | element 16, asphere |
| 31 | -11.998 | 16.58 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.28929E-05 | 9.58096E-09 | -9.06906E-12 | 2.4226E-15 |
| 4 | -0.649 | -1.8266E-05 | -7.03189E-08 | 1.54826E-10 | -3.96107E-13 |
| 11 | 0 | 6.17651E-06 | -2.11234E-08 | -1.23434E-10 | 0 |
| 12 | 0 | 1.19868E-05 | -3.46626E-08 | -4.23616E-11 | 0 |
| 28 | 0 | 1.07783E-04 | 8.79284E-07 | 0 | 0 |
| 29 | 0 | 8.68528E-05 | 3.0394E-07 | -6.27914E-10 | 0 |
| 30 | 0 | 6.98081E-06 | 2.02837E-07 | -9.66083E-10 | 0 |
| 31 | 0 | 8.4086E-05 | 1.23009E-07 | 1.07969E-09 | -3.05235E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.14 | mm | 0.0286 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 58.575 deg | 10.51 | mm | 0.21 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
