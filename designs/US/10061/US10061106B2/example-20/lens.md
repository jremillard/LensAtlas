# Zoom lens, 17 elements, 12.24 to 97.92 mm, f/4.06 to 4.05

- lens: US10061106B2/example-20
- source: US10061106B2
- example: Example 20, TABLE-US-00020 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.24 to 97.92
- f_number: 4.06 to 4.05
- half_field_deg: 41.77 to 6.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 6 aspheric surfaces. The focal length is 12.24 to 97.92 mm at f/4.06
to 4.05, with a half field of 41.77 to 6.06 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 12.24 | 4.06 | 41.77 | 0.6 | 34.23 | 2.4 | 4.48 |
| 2 | 34.63 | 4.03 | 16.87 | 23.25 | 11.77 | 9.43 | 12.78 |
| 3 | 97.92 | 4.05 | 6.06 | 53.47 | 1.3 | 16 | 12.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90 | 2.25 | 1.85478 / 24.8 | element 1 |
| 2 | 65.454 | 7.76 | 1.497 / 81.54 | element 2 |
| 3 | 20927.998 | 0.15 | air |  |
| 4 | 59.213 | 5.26 | 1.497 / 81.54 | element 3 |
| 5 | 171.192 | d5 | air |  |
| 6 | -5028.066 | 1.5 | 1.88202 / 37.22 | element 4, asphere |
| 7 | 15.068 | 7.45 | air | asphere |
| 8 | -20.468 | 1 | 1.618 / 63.4 | element 5 |
| 9 | 36.32 | 6 | 2.00069 / 25.46 | element 6 |
| 10 | -35.963 | 2.38 | air |  |
| 11 | -19.044 | 1 | 1.883 / 40.76 | element 7 |
| 12 | -34.702 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 21.251 | 6.66 | 1.58313 / 59.38 | element 8, asphere |
| 15 | 11979.842 | 1.33 | air | asphere |
| 16 | 39.852 | 3.68 | 1.497 / 81.54 | element 9 |
| 17 | -45.826 | 0.4 | air |  |
| 18 | 60.222 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 14.439 | 3.01 | 1.497 / 81.54 | element 11 |
| 20 | 30.786 | 1.2 | air |  |
| 21 | 22.835 | 0.8 | 1.85478 / 24.8 | element 12 |
| 22 | 17.035 | 5.25 | 1.58313 / 59.38 | element 13 |
| 23 | -46.877 | d23 | air | asphere |
| 24 | 204.227 | 0.9 | 1.83481 / 42.73 | element 14 |
| 25 | 10.978 | 3.15 | 1.80809 / 22.76 | element 15 |
| 26 | 18.341 | d26 | air |  |
| 27 | 62.161 | 8.73 | 1.497 / 81.54 | element 16, asphere |
| 28 | -16.373 | 1.3 | 2.001 / 29.13 | element 17 |
| 29 | -21.214 | 12.74 | air |  |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.27605E-07 | 1.0552E-07 | -3.98597E-10 | 6.60399E-13 |
| 7 | 0 | -2.44732E-05 | 4.79428E-08 | 4.1399E-10 | -1.3546E-12 |
| 14 | 0 | -9.32034E-06 | -2.28948E-08 | -1.25381E-11 | 0 |
| 15 | 0 | 2.52025E-05 | -3.19289E-08 | 2.30417E-11 | 0 |
| 23 | 0 | 8.615E-06 | 2.2031E-08 | 0 | 0 |
| 27 | 0 | -5.27238E-06 | 4.45361E-08 | -5.86662E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.24 | mm | 0.049 | printed | TABLE-US-00020 or the text next to it |
| f_2 | focal length | position 2 | 34.63 | mm | 0.139 | printed | TABLE-US-00020 or the text next to it |
| f_3 | focal length | position 3 | 97.92 | mm | 0.392 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
