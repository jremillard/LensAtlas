# Wide-angle lens, 7 elements, 5.084 mm, f/1.6

- lens: US10698183B2/table-1
- source: US10698183B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.084
- f_number: 1.6
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 7 elements
and 6 aspheric surfaces. The focal length is 5.084 mm at f/1.6, with a half field of 60 degrees.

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
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.41 | 2.035 | 1.77377 / 47.2 | element 1, asphere |
| 2 | 2.977 | 2.578 | air | asphere |
| 3 | -5.951 | 2.692 | 1.94595 / 18 | element 2 |
| 4 | -8.304 | -0.147 | air |  |
| 5 | infinity | 0.924 | air | stop |
| 6 | -171.308 | 3.213 | 1.95375 / 32.3 | element 3 |
| 7 | -16.528 | 2.04 | air |  |
| 8 | infinity | 0 | air |  |
| 9 | 9.513 | 4.003 | 1.4971 / 81.6 | element 4, asphere |
| 10 | -9.384 | 0.421 | air | asphere |
| 11 | -2181.88 | 0.632 | 1.84666 / 23.8 | element 5 |
| 12 | 8.197 | 3.42 | 1.4971 / 81.6 | element 6 |
| 13 | -13.609 | 0.696 | air |  |
| 14 | infinity | 0.696 | air |  |
| 15 | 9.497 | 2.518 | 1.55332 / 71.7 | element 7, asphere |
| 16 | 15.535 | 3.987 | air | asphere |
| 17 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.0806 | -2.06833E-03 | -4.36869E-06 | 2.17249E-06 | -6.56251E-08 | 6.41029E-10 |
| 2 | -1.0194 | -1.16774E-03 | 6.15473E-05 | 1.41572E-05 | -1.38215E-06 | 1.49751E-07 |
| 9 | 0 | -1.81955E-04 | 1.60216E-05 | -6.77504E-07 | 4.61939E-08 | -7.68142E-10 |
| 10 | 0 | 4.88626E-04 | 1.68242E-05 | -3.1569E-07 | 2.11008E-08 | 1.83136E-10 |
| 15 | 0 | -7.90661E-04 | 2.45188E-05 | -1.29056E-06 | 4.19311E-08 | -1.79442E-10 |
| 16 | 0 | -1.78618E-03 | 4.00672E-05 | -7.98307E-07 | 6.76882E-09 | 7.25306E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.084 | mm | 0.0203 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 60 deg | 4.032 | mm | 0.0806 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
