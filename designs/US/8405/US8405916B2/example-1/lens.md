# Zoom lens, 14 elements, 7.23 to 139.96 mm, f/1.83 to 4

- lens: US8405916B2/example-1
- source: US8405916B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.23 to 139.96
- f_number: 1.83 to 4
- half_field_deg: 41.1 to 2.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 5 aspheric surfaces. The focal length is 7.23 to 139.96
mm at f/1.83 to 4, with a half field of 41.1 to 2.6 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d23 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.23 | 1.83 | 41.1 | 2.11 | 39.56 | 11.26 | 10.6 | 9.47 | 1.294882 |
| 2 | 48.39 | 3.6 | 7.48 | 37.02 | 5.46 | 9.07 | 23.43 | 14.87 | 1.282251 |
| 3 | 139.96 | 4 | 2.6 | 47.09 | 1.32 | 2.64 | 38.71 | 4.15 | 1.284433 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.784 | 1.7 | 2.0033 / 28.3 | element 1 |
| 2 | 41.204 | 5.11 | 1.497 / 81.5 | element 2 |
| 3 | 96.04 | 0.1 | air |  |
| 4 | 69.73 | 3.15 | 1.43387 / 95.1 | element 3 |
| 5 | 189.387 | 0.1 | air |  |
| 6 | 51.65 | 4.43 | 1.72916 / 54.7 | element 4 |
| 7 | 249.664 | d7 | air |  |
| 8 | -292.672 | 1 | 1.883 / 40.8 | element 5 |
| 9 | 11.36 | 6.5 | air | asphere |
| 10 | -27.295 | 0.8 | 1.834 / 37.2 | element 6, asphere |
| 11 | 700.903 | 0.11 | air |  |
| 12 | 36.65 | 2.72 | 1.94595 / 18 | element 7 |
| 13 | -111.573 | 0.7 | air |  |
| 14 | -48.737 | 0.8 | 1.883 / 40.8 | element 8 |
| 15 | -54.372 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 13.226 | 4 | 1.741 / 52.6 | element 9, asphere |
| 18 | 124.987 | 0.86 | air |  |
| 19 | 20.603 | 0.86 | 1.7552 / 27.5 | element 10, asphere |
| 20 | 12.387 | 3.1 | air |  |
| 21 | 26.78 | 0.72 | 1.834 / 37.2 | element 11 |
| 22 | 10.533 | 3.7 | 1.497 / 81.5 | element 12 |
| 23 | -172.392 | d23 | air |  |
| 24 | 27.026 | 3.3 | 1.6968 / 55.5 | element 13, asphere |
| 25 | -41.388 | 1 | 1.64769 / 33.8 | element 14 |
| 26 | 227.428 | d26 | air |  |
| 27 | infinity | 2.46 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 9 | -0.20233 | 2.56286E-05 | -3.27761E-05 | 2.42283E-06 | -1.73684E-07 | -6.28855E-08 | -3.01749E-09 | -2.72191E-10 |
| 10 | -0.940387 | -1.19001E-05 | -4.16204E-06 | -1.42665E-06 | -2.04117E-07 | -1.93479E-08 | 4.30139E-09 | 8.46186E-10 |
| 17 | -0.530481 | -1.1381E-05 | 8.55216E-06 | 1.95274E-06 | 8.0329E-09 | -2.65021E-08 | 5.06159E-10 | 2.22806E-10 |
| 19 | -1.24137 | 1.54802E-05 | -1.79087E-05 | -2.37173E-07 | -2.82094E-08 | -1.89851E-08 | -2.03466E-10 | 1.78436E-10 |
| 24 | -1.92754 | 1.90489E-06 | 5.02869E-06 | 2.39479E-06 | -1.81098E-07 | -4.08024E-09 | 1.65543E-09 | -1.20661E-10 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 9 | 2.93287E-10 | -1.96319E-12 | -2.16374E-12 |
| 10 | -4.32552E-11 | -7.74305E-12 | 1.90035E-14 |
| 17 | 3.98319E-12 | -2.2829E-13 | -1.2007E-14 |
| 19 | -1.4018E-11 | -1.30859E-12 | -7.89098E-14 |
| 24 | -3.15801E-13 | 6.58939E-13 | -2.56726E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.23 | mm | 0.0289 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 48.39 | mm | 0.194 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 139.96 | mm | 0.56 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.3 | mm | 0.07 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
