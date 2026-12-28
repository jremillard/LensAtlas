# Telephoto lens, 20 elements, 85.03 mm, f/2.7

- lens: US9405107B2/example-5
- source: US9405107B2
- example: Example 5, TABLE-US-00013 in text.md
- type: telephoto lens
- elements: 20
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85.03
- f_number: 2.7
- half_field_deg: 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has
20 elements and one aspheric surface. The focal length is 85.03 mm at f/2.7, with a half field of
10.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.6565 | 3.2 | 1.8061 / 40.92 | element 1 |
| 2 | 80.0446 | 15 | 1.497 / 81.54 | element 2 |
| 3 | -819.4663 | 23.65 | air |  |
| 4 | 124.973 | 3.2 | 1.80518 / 25.42 | element 3 |
| 5 | 88.6055 | 11.09 | 1.497 / 81.54 | element 4 |
| 6 | 3326.3024 | 0.5 | air |  |
| 7 | 111.1353 | 8.96 | 1.497 / 81.54 | element 5 |
| 8 | -1851.8881 | 5.66 | air |  |
| 9 | -111.3108 | 2.5 | 1.51633 / 64.14 | element 6, asphere |
| 10 | 75.5822 | 5.1 | air |  |
| 11 | -249.4503 | 6.34 | 1.80518 / 25.42 | element 7 |
| 12 | -53.19 | 2.5 | 1.6727 / 32.1 | element 8 |
| 13 | -224.6834 | 2.39 | air |  |
| 14 | 570.3478 | 2 | 1.6968 / 55.53 | element 9 |
| 15 | 30.4677 | 4.85 | 1.80518 / 25.42 | element 10 |
| 16 | 67.5947 | 3.96 | air |  |
| 17 | -87.5197 | 1.7 | 1.804 / 46.58 | element 11 |
| 18 | 221.8103 | 57.85 | air |  |
| 19 | 123.6653 | 5.17 | 1.6968 / 55.53 | element 12 |
| 20 | -122.2231 | 0.2 | air |  |
| 21 | 51.0461 | 5.72 | 1.6968 / 55.53 | element 13 |
| 22 | 438.763 | 0.2 | air |  |
| 23 | 44.795 | 9 | 1.497 / 81.54 | element 14 |
| 24 | -67.1466 | 1.7 | 1.8061 / 33.27 | element 15 |
| 25 | 57.7632 | 5.19 | air |  |
| 26 | infinity | 8.6 | air | stop |
| 27 | 96.6742 | 4.65 | 1.80518 / 25.42 | element 16 |
| 28 | -71.7566 | 0.27 | air |  |
| 29 | -1385.6667 | 1.5 | 1.80518 / 25.42 | element 17 |
| 30 | 24.8402 | 4.84 | air |  |
| 31 | 42.9357 | 11.02 | 1.64769 / 33.79 | element 18 |
| 32 | -21.4586 | 1.7 | 1.8061 / 40.92 | element 19 |
| 33 | 61.2464 | 17.23 | air |  |
| 34 | 38.7952 | 6.26 | 1.51633 / 64.14 | element 20 |
| 35 | -727.9122 | 26.8 | air |  |
| 36 | infinity | 2.3 | 1.51633 / 64.14 |  |
| 37 | infinity | 5.04 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 9 | -18.89084 | -1.119062E-06 | -6.1560835E-10 | 7.7734376E-10 | 2.8832307E-11 | -8.3740814E-13 | -6.2654221E-14 | 5.6564295E-17 |

| surface | A11 | A12 |
|---|---|---|
| 9 | 1.4858024E-16 | -3.1209113E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85.03 | mm | 0.34 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
