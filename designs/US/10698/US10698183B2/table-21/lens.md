# Wide-angle lens, 7 elements, 5.8 mm, f/1.6

- lens: US10698183B2/table-21
- source: US10698183B2
- example: Table 21, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.8
- f_number: 1.6
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 7 elements
and 6 aspheric surfaces. The focal length is 5.8 mm at f/1.6, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.89 | 2.842 | 1.77377 / 47.2 | element 1, asphere |
| 2 | 3.113 | 2.749 | air | asphere |
| 3 | -6.156 | 0.593 | 1.51742 / 52.2 | element 2 |
| 4 | 32.437 | 2.767 | 1.95375 / 32.3 | element 3 |
| 5 | -11.01 | -0.256 | air |  |
| 6 | infinity | 1.888 | air | stop |
| 7 | infinity | 1.351 | air |  |
| 8 | 9.056 | 4 | 1.55332 / 71.7 | element 4, asphere |
| 9 | -9.419 | 0.101 | air | asphere |
| 10 | -45.392 | 0.8 | 1.75211 / 25.1 | element 5 |
| 11 | 8.923 | 3.594 | 1.55032 / 75.5 | element 6 |
| 12 | -10.431 | 2.569 | air |  |
| 13 | 11.79 | 2.5 | 1.58313 / 59.5 | element 7, asphere |
| 14 | 18.915 | 3.555 | air | asphere |
| 15 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -5 | -4.97852E-04 | -6.10143E-05 | 3.3992E-06 | -7.00278E-08 | 5.46394E-10 |
| 2 | -1 | -2.46736E-03 | -1.05182E-04 | 2.80112E-05 | -1.81295E-06 | 6.73457E-08 |
| 8 | 0 | -2.84607E-04 | -1.04415E-05 | 3.48782E-06 | -2.76157E-07 | 8.04242E-09 |
| 9 | 0 | 6.48133E-04 | 3.42326E-06 | 8.13266E-07 | -7.7735E-08 | 2.74876E-09 |
| 13 | 0 | -3.7307E-04 | 1.90051E-05 | -2.02388E-06 | 6.90464E-08 | -1.38689E-09 |
| 14 | 0 | -1.66424E-03 | 5.52026E-05 | -3.24733E-06 | 9.04127E-08 | -1.21105E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.8 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 60 deg | 4.032 | mm | 0.0806 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
