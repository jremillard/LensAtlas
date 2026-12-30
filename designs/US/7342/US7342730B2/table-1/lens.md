# Zoom lens, 12 elements, 4.15 to 32.04 mm, f/2.88 to 4.12

- lens: US7342730B2/table-1
- source: US7342730B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.15 to 32.04
- f_number: 2.88 to 4.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Zoom lens optical system". It has 12
elements and 4 aspheric surfaces. The focal length is 4.15 to 32.04 mm at f/2.88 to 4.12. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d3 | d11 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 4.15 | 2.88 | 1.5 | 17.828 | 1 | 3.032 | 2.338 |
| 2 | 11.5 | 3.2 | 15.161 | 5.556 | 3.155 | 3.803 | 6.026 |
| 3 | 32.04 | 4.12 | 30.315 | 1.5 | 4.439 | 14.965 | 4.492 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.909 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 24.696 | 5.49 | 1.77250 / 49.6 | element 2 |
| 3 | 139.460 | d3 | air |  |
| 4 | 34.465 | 0.9 | 1.88300 / 40.8 | element 3 |
| 5 | 8.558 | 3.38 | air |  |
| 6 | 300.000 | 1.3 | 1.80500 / 40.7 | element 4 |
| 7 | 7.406 | 2.29 | air | asphere |
| 8 | 14.250 | 3.21 | 1.84666 / 23.8 | element 5 |
| 9 | -17.372 | 0.58 | air |  |
| 10 | -12.356 | 0.8 | 1.88300 / 40.8 | element 6 |
| 11 | -200.000 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 9.120 | 2.77 | 1.58290 / 58.9 | element 7, asphere |
| 14 | -37.935 | 0.1 | air | asphere |
| 15 | 8.153 | 2.38 | 1.49700 / 81.6 | element 8 |
| 16 | 23.007 | 1 | 1.84666 / 23.8 | element 9 |
| 17 | 5.956 | 0.74 | air |  |
| 18 | 14.134 | 1.94 | 1.48749 / 70.4 | element 10 |
| 19 | -34.031 | d19 | air |  |
| 20 | 40.368 | 1.5 | 1.51500 / 63.0 | element 11 |
| 21 | 53.880 | d21 | air | asphere |
| 22 | 10.877 | 2.1 | 1.48749 / 70.4 | element 12 |
| 23 | 30.159 | d23 | air |  |
| 24 | infinity | 1.22 | 1.51680 / 64.2 | prism, filter or cover glass |
| 25 | infinity | 1.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1 | -5.87266E-05 | 6.46273E-07 | -4.68387E-08 | 3.91263E-10 |
| 13 | -1 | -3.48648E-05 | -3.00931E-06 | -3.70329E-08 | 1.03273E-09 |
| 14 | -1 | -1.43578E-05 | -1.31604E-06 | -2.29296E-07 | 6.84268E-09 |
| 21 | -1 | 1.4701E-04 | -1.94538E-06 | 8.1058E-08 | -6.28292E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.15 | mm | 0.0166 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.1 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.5 | mm | 0.046 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.1 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 32.04 | mm | 0.128 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.1 | mm | 0.016 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
