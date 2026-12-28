# Zoom lens, 15 elements, 14.29 to 147.28 mm, f/4.08 to 5.77

- lens: US8238035B2/example-1
- source: US8238035B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.29 to 147.28
- f_number: 4.08 to 5.77
- half_field_deg: 40.1 to 4.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 15 elements and 6 aspheric surfaces. The focal length is 14.29 to 147.28 mm at
f/4.08 to 5.77, with a half field of 40.1 to 4.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d16 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.29 | 4.08 | 40.1 | 0.5 | 2.706 | 12.772 | 5.081 | 6.424 | 11.899 |
| 2 | 45.79 | 5.68 | 13.8 | 21.229 | 2.877 | 5.692 | 2.261 | 2.394 | 32.807 |
| 3 | 147.28 | 5.77 | 4.4 | 46.316 | 6.149 | 1.402 | 0.983 | 1.175 | 42.342 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.429 | 2.1 | 1.8 / 29.84 | element 1 |
| 2 | 51.934 | 0.2 | air |  |
| 3 | 51.586 | 6.75 | 1.497 / 81.54 | element 2 |
| 4 | -350.456 | 0.15 | air |  |
| 5 | 45.821 | 4.65 | 1.618 / 63.33 | element 3 |
| 6 | 139.892 | d6 | air |  |
| 7 | 92.127 | 1.2 | 1.80476 / 40.87 | element 4, asphere |
| 8 | 13.098 | 5.1 | air | asphere |
| 9 | -27.15 | 0.9 | 1.7725 / 49.6 | element 5 |
| 10 | 168.754 | 0.15 | air |  |
| 11 | 25.991 | 3.05 | 1.80518 / 25.42 | element 6 |
| 12 | -57.701 | d12 | air |  |
| 13 | -16.073 | 0.9 | 1.788 / 47.37 | element 7 |
| 14 | 18.419 | 2.7 | 1.7552 / 27.51 | element 8 |
| 15 | -94.698 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 20.03 | 4.5 | 1.58313 / 59.38 | element 9, asphere |
| 18 | -67.433 | 0.15 | air | asphere |
| 19 | 16.633 | 3.4 | 1.618 / 63.33 | element 10 |
| 20 | -236.437 | 0.9 | 1.90366 / 31.32 | element 11 |
| 21 | 16.385 | d21 | air |  |
| 22 | 16.893 | 8.499 | 1.4965 / 81.53 | element 12, asphere |
| 23 | -21.997 | 6.153 | air | asphere |
| 24 | -27.909 | 1.9 | 1.53172 / 48.84 | element 13 |
| 25 | -16.073 | 1.2 | 1.883 / 40.76 | element 14 |
| 26 | 32.284 | 3 | 1.69895 / 30.13 | element 15 |
| 27 | -48.781 | d27 | air |  |
| 28 | infinity | 4.082 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 44.417 | 4.2031E-05 | -7.4052E-07 | 7.3001E-09 | -3.6364E-11 | 7.0703E-14 |
| 8 | 0.4167 | 2.0472E-05 | -8.4199E-07 | 4.8452E-09 | -1.7103E-11 | 0 |
| 17 | 0.0084 | -2.0286E-05 | 1.739E-07 | -2.2692E-09 | 1.9132E-11 | 0 |
| 18 | -75.9294 | -2.2343E-05 | 4.5417E-07 | -3.2814E-09 | 1.727E-12 | 2.0758E-13 |
| 22 | 0.1523 | -1.1838E-05 | 4.4451E-07 | 2.5858E-10 | 2.7464E-11 | 0 |
| 23 | -0.763 | 6.4571E-05 | 4.9448E-07 | 6.726E-10 | 4.8251E-11 | 4.2985E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.29 | mm | 0.0572 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.1 deg, position 1 | 10.61 | mm | 0.212 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 45.79 | mm | 0.183 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 147.28 | mm | 0.589 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
