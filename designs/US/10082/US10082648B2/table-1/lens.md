# Wide-angle lens, 5 elements, 6.26 mm, f/1.66

- lens: US10082648B2/table-1
- source: US10082648B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.26
- f_number: 1.66
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 5 elements
and 4 aspheric surfaces. The focal length is 6.26 mm at f/1.66, with a half field of 50 degrees.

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
| 1 | 6.968 | 4.936 | 1.58313 / 59.5 | element 1, asphere |
| 2 | 2.206 | 4.352 | air | asphere |
| 3 | 16.598 | 3.9 | 1.83481 / 42.7 | element 2 |
| 4 | -19.444 | 0.788 | air |  |
| 5 | infinity | 2.834 | air | stop |
| 6 | 8.751 | 1 | 1.94595 / 18 | element 3 |
| 7 | 5.386 | 3.8 | 1.55032 / 75.5 | element 4 |
| 8 | -12.923 | 0.889 | air |  |
| 9 | 6.749 | 2.5 | 1.55332 / 71.7 | element 5, asphere |
| 10 | 14.838 | 3.055 | air | asphere |
| 11 | infinity | 1.9 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | -5.92209E-04 | -3.49682E-05 | 8.18439E-07 | -5.71683E-09 |
| 2 | -1 | -1.83724E-03 | -2.7705E-04 | 2.2294E-05 | -5.45134E-07 |
| 9 | 0 | 3.35987E-05 | 2.07529E-05 | -1.4926E-06 | 5.03668E-08 |
| 10 | 0 | 6.61187E-04 | 2.50849E-05 | -2.67851E-06 | 9.50132E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.26 | mm | 0.025 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 50 deg | 3.82 | mm | 0.0764 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
