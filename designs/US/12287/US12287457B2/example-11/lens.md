# Camera lens, 18 elements, 32.024 mm, f/1.03

- lens: US12287457B2/example-11
- source: US12287457B2
- example: Example 11, TABLE-US-00039 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.024
- f_number: 1.03
- half_field_deg: 24.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
18 elements and 2 aspheric surfaces. The focal length is 32.024 mm at f/1.03, with a half field of
24.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -151.19402 | 2 | 1.58913 / 61.13 | element 1 |
| 2 | 37.53623 | 11.449 | air |  |
| 3 | -75.73247 | 1.86 | 1.85896 / 22.73 | element 2 |
| 4 | 134.29951 | 8.009 | 1.883 / 39.22 | element 3 |
| 5 | -108.41655 | 0.213 | air |  |
| 6 | 77.2835 | 6.218 | 1.98613 / 16.48 | element 4 |
| 7 | -6547.91108 | 2 | air |  |
| 8 | -206.55417 | 5.458 | 1.883 / 39.22 | element 5 |
| 9 | -63.36178 | 1.61 | 1.60342 / 38.03 | element 6 |
| 10 | 108.74912 | 1.646 | air |  |
| 11 | 241.12138 | 13.58 | 1.62041 / 60.29 | element 7 |
| 12 | -34.85264 | 2.01 | 1.5927 / 35.31 | element 8 |
| 13 | -146.01224 | 0.1 | air |  |
| 14 | 223.84497 | 3.027 | 1.62041 / 60.29 | element 9 |
| 15 | -4817.49702 | 0.1 | air |  |
| 16 | 89.62817 | 3.361 | 1.62041 / 60.29 | element 10 |
| 17 | 184.74945 | 0.1 | air |  |
| 18 | 72.49645 | 3.355 | 1.63854 / 55.38 | element 11 |
| 19 | 126.49572 | 0 | air |  |
| 20 | 34.03799 | 15.012 | 1.755 / 52.32 | element 12 |
| 21 | -55.54254 | 2.8 | 1.7552 / 27.51 | element 13 |
| 22 | 24.62367 | 7.066 | air |  |
| 23 | infinity | 10.669 | air | stop |
| 24 | -13.60688 | 1.7 | 1.68948 / 31.02 | element 14, asphere |
| 25 | -19.41617 | 0.1 | air | asphere |
| 26 | 156.78052 | 5 | 1.8707 / 40.73 | element 15 |
| 27 | -31.38198 | 1.22 | 1.69895 / 30.13 | element 16 |
| 28 | 120.18287 | 6.475 | 1.883 / 39.22 | element 17 |
| 29 | -30.69544 | 1.5 | air |  |
| 30 | -125.00563 | 1.3 | 1.48749 / 70.24 | element 18 |
| 31 | infinity | 11.016 | air |  |
| 32 | infinity | 2.15 | 1.54763 / 54.98 |  |
| 33 | infinity | 1.31 | air |  |
| 34 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 35 | infinity | 1.124 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 24 | 0 | 1.6825325E-04 | -2.1723456E-06 | 9.2098668E-08 | -2.2915037E-09 | 3.4849647E-11 | -3.2818181E-13 | 1.870182E-15 |
| 25 | 0 | 1.4660302E-04 | -9.5411287E-07 | 1.4478108E-08 | 1.1584303E-10 | -8.2608047E-12 | 1.3302562E-13 | -1.0460595E-15 |

| surface | A18 | A20 |
|---|---|---|
| 24 | -5.8954769E-18 | 7.8960041E-21 |
| 25 | 4.1491271E-18 | -6.6428045E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.024 | mm | 0.128 | printed | TABLE-US-00039 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
