# Wide-angle lens, 6 elements, 10.5 mm, f/2.8

- lens: US10976522B2/table-16
- source: US10976522B2
- example: Table 16, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.5
- f_number: 2.8
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 6 elements
and 8 aspheric surfaces. The focal length is 10.5 mm at f/2.8, with a half field of 47.5 degrees.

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
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.67 | 7.519 | 1.55332 / 71.7 | element 1, asphere |
| 2 | 5.65 | 1.402 | air | asphere |
| 3 | 50.839 | 2.076 | 1.82115 / 24.1 | element 2, asphere |
| 4 | 13.311 | 5.47 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 5.673 | 1.5 | 1.55332 / 71.7 | element 3, asphere |
| 7 | 481.627 | 0.1 | air | asphere |
| 8 | 14.979 | 1.645 | 1.55032 / 75.5 | element 4 |
| 9 | -14.979 | 0.7 | 1.80518 / 25.5 | element 5 |
| 10 | 13.019 | 0.1 | air |  |
| 11 | 5.813 | 2.954 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -5.749 | 2.055 | air | asphere |
| 13 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -3.80056E-04 | -4.68585E-05 | 1.6373E-06 | -1.16499E-06 | 5.1715E-08 | -9.99113E-10 | 8.12299E-12 |
| 2 | -1 | -3.05202E-03 | 9.11228E-04 | -2.25029E-04 | 7.07205E-06 | 1.41834E-06 | -1.0988E-07 | 2.23537E-09 |
| 3 | -1 | 0 | 8.27426E-03 | -1.03965E-03 | 7.7708E-05 | -3.09459E-06 | 5.00864E-08 | 0 |
| 4 | -1 | 0 | 1.00936E-02 | -2.07292E-03 | 2.02109E-04 | -1.02253E-05 | 2.10735E-07 | 0 |
| 6 | 0 | 0 | -1.86732E-03 | 8.29552E-04 | 2.46472E-04 | -5.28461E-04 | 0 | 0 |
| 7 | 0 | 0 | 8.76462E-04 | 8.31948E-04 | 1.18117E-05 | -9.06662E-05 | 0 | 0 |
| 11 | 0 | 0 | -2.17872E-03 | -1.56166E-04 | 1.14937E-04 | -1.13989E-05 | 3.56844E-07 | 0 |
| 12 | 0 | 0 | -1.89998E-02 | 5.03376E-03 | -8.23333E-04 | 7.83692E-05 | -2.82353E-06 | 0 |

| surface | A16 | A18 |
|---|---|---|
| 1 | -9.59135E-15 | -1.31691E-16 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.5 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 47.5 deg | 2.784 | mm | 0.0557 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
