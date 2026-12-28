# Camera lens, 9 elements, 44.2 mm, f/3.54

- lens: US11442245B2/example-4
- source: US11442245B2
- example: Example 4, TABLE-US-00013 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 44.2
- f_number: 3.54
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 2 aspheric surfaces. The focal length is 44.2 mm at f/3.54, with a half field of 31.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.161 | 0.76 | 1.6727 / 32.1 | element 1 |
| 2 | 15.601 | 2.3 | 1.804 / 46.58 | element 2 |
| 3 | 48.72 | 5.37 | air |  |
| 4 | infinity | 4.82 | air | stop |
| 5 | -46.768 | 0.81 | 1.60342 / 38.03 | element 3 |
| 6 | 17.896 | 3.55 | 1.8515 / 40.78 | element 4 |
| 7 | -37.62 | 1.3 | air |  |
| 8 | -15.846 | 0.76 | 1.54814 / 45.78 | element 5 |
| 9 | 24.793 | 5.68 | 1.6516 / 58.55 | element 6 |
| 10 | -19.444 | 4.34 | air |  |
| 11 | -25.527 | 1.25 | 1.774 / 49.6 | element 7, asphere |
| 12 | -26.54 | 4.47 | air | asphere |
| 13 | -17.751 | 2.76 | 1.80518 / 25.42 | element 8 |
| 14 | -95.649 | 1.56 | air |  |
| 15 | 954.163 | 5.21 | 1.963 / 24.11 | element 9 |
| 16 | -56.789 | 11.07 | air |  |
| 17 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 18 | infinity | 1.06592 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0 | 7.1817193E-05 | -6.4461023E-06 | 7.1033849E-07 | 3.1399725E-08 | -4.9142794E-09 | -3.5189268E-10 | -1.3719128E-11 |
| 12 | 0 | 1.1128434E-04 | -1.5144397E-05 | 1.9132423E-06 | -3.5732597E-10 | -7.5444206E-09 | -4.4101884E-10 | 9.1082269E-12 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 11 | 2.304711E-12 | 1.9463475E-13 | 2.3660184E-15 | -7.9887108E-16 | 6.1511353E-17 | -1.5291807E-17 | -2.4944063E-18 |
| 12 | 2.3076457E-12 | 2.3329482E-13 | 6.7500117E-15 | -7.9799225E-16 | -1.598617E-16 | -5.9709336E-18 | -1.4867271E-20 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 11 | 4.2520378E-19 | -5.6960778E-21 | -6.9631398E-22 |
| 12 | -2.5583406E-20 | 2.6038303E-20 | -1.4406905E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.2 | mm | 0.177 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.01 | mm | 0.056 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
