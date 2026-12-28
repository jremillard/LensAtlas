# Wide-angle lens, 6 elements, 6.27 mm, f/1.6

- lens: US10082648B2/table-37
- source: US10082648B2
- example: Table 37, TABLE-US-00037 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.27
- f_number: 1.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 6 elements
and 6 aspheric surfaces. The focal length is 6.27 mm at f/1.6, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.563 | 2.893 | 1.58913 / 61.3 | element 1, asphere |
| 2 | 2.756 | 3.376 | air | asphere |
| 3 | -6.672 | 2.247 | 1.85135 / 40.1 | element 2, asphere |
| 4 | -6.399 | -0.434 | air | asphere |
| 5 | infinity | 3.102 | air | stop |
| 6 | 62.161 | 3.123 | 1.59282 / 68.6 | element 3 |
| 7 | -8.555 | 0.1 | air |  |
| 8 | 12.136 | 3.189 | 1.83481 / 42.7 | element 4 |
| 9 | -15.408 | 0.8 | 1.94595 / 18 | element 5 |
| 10 | 20.604 | 0.409 | air |  |
| 11 | 14.263 | 4.115 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -135.674 | 3.055 | air | asphere |
| 13 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -2.89349E-04 | -8.99891E-04 | -5.60232E-05 | 4.18669E-07 | 1.19427E-07 | -4.20148E-09 | 4.38636E-11 |
| 2 | -1 | 0 | -2.00874E-03 | -8.11287E-05 | -3.54775E-05 | 9.91674E-06 | -8.21335E-07 | 2.5729E-08 |
| 3 | -1 | 0 | -2.28195E-03 | 7.94055E-05 | -3.97875E-05 | 7.22797E-06 | -4.44E-07 | 0 |
| 4 | -1 | 0 | -9.54252E-04 | 2.96517E-05 | -6.27985E-06 | 7.83979E-07 | -3.51431E-08 | 0 |
| 11 | 0 | 0 | -2.53188E-04 | 2.31737E-05 | -1.48152E-06 | 4.24313E-08 | -3.95478E-10 | 0 |
| 12 | 0 | 0 | -1.62301E-03 | 1.05056E-04 | -2.80912E-06 | -1.56731E-08 | 1.82684E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.27 | mm | 0.0251 | printed | TABLE-US-00037 or the text next to it |
| ih | image height of the chief ray, magnitude | 50 deg | 3.82 | mm | 0.0764 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
