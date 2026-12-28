# Camera lens, 19 elements, 32.026 mm, f/1.03

- lens: US12287457B2/example-3
- source: US12287457B2
- example: Example 3, TABLE-US-00009 in text.md
- type: camera lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.026
- f_number: 1.03
- half_field_deg: 24.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
19 elements and 2 aspheric surfaces. The focal length is 32.026 mm at f/1.03, with a half field of
24.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -165.4235 | 2 | 1.58913 / 61.13 | element 1 |
| 2 | 38.02493 | 11.171 | air |  |
| 3 | -78.90205 | 1.86 | 1.85896 / 22.73 | element 2 |
| 4 | 135.03359 | 8.673 | 1.883 / 39.22 | element 3 |
| 5 | -125.34332 | 0.388 | air |  |
| 6 | 81.38853 | 6.229 | 1.98613 / 16.48 | element 4 |
| 7 | -1164.55245 | 2 | air |  |
| 8 | -176.2372 | 5.057 | 1.883 / 39.22 | element 5 |
| 9 | -65.39636 | 1.61 | 1.60342 / 38.03 | element 6 |
| 10 | 117.84539 | 1.449 | air |  |
| 11 | 248.1296 | 13.269 | 1.62041 / 60.29 | element 7 |
| 12 | -35.62036 | 2.01 | 1.5927 / 35.31 | element 8 |
| 13 | -142.31708 | 0.1 | air |  |
| 14 | 226.48778 | 3.068 | 1.62041 / 60.29 | element 9 |
| 15 | -2645.65433 | 0.1 | air |  |
| 16 | 86.52768 | 3.52 | 1.62041 / 60.29 | element 10 |
| 17 | 191.08772 | 0.1 | air |  |
| 18 | 75.79354 | 3.706 | 1.63854 / 55.38 | element 11 |
| 19 | 171.58105 | 0 | air |  |
| 20 | 33.82444 | 14.858 | 1.755 / 52.32 | element 12 |
| 21 | -58.88844 | 1.01 | 1.74 / 28.3 | element 13 |
| 22 | 51.73381 | 0.5 | air |  |
| 23 | 61.33515 | 1.3 | 1.80518 / 25.42 | element 14 |
| 24 | 25.36951 | 7 | air |  |
| 25 | infinity | 10.596 | air | stop |
| 26 | -13.61427 | 1.7 | 1.68948 / 31.02 | element 15, asphere |
| 27 | -19.19138 | 0.1 | air | asphere |
| 28 | 141.72239 | 5 | 1.8707 / 40.73 | element 16 |
| 29 | -34.64752 | 1.22 | 1.69895 / 30.13 | element 17 |
| 30 | 114.02867 | 6.434 | 1.883 / 39.22 | element 18 |
| 31 | -30.99263 | 1.5 | air |  |
| 32 | -125.00563 | 1.3 | 1.48749 / 70.24 | element 19 |
| 33 | infinity | 11 | air |  |
| 34 | infinity | 2.15 | 1.54763 / 54.98 |  |
| 35 | infinity | 1.31 | air |  |
| 36 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 37 | infinity | 1.122 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 26 | 0 | 1.6825325E-04 | -2.1553844E-06 | 9.2157099E-08 | -2.2926119E-09 | 3.4857987E-11 | -3.2821584E-13 | 1.870182E-15 |
| 27 | 0 | 1.4660302E-04 | -9.3570707E-07 | 1.4440237E-08 | 1.1596827E-10 | -8.2569738E-12 | 1.3298821E-13 | -1.0460064E-15 |

| surface | A18 | A20 |
|---|---|---|
| 26 | -5.8954769E-18 | 7.8960041E-21 |
| 27 | 4.1491271E-18 | -6.6428045E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.026 | mm | 0.128 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
