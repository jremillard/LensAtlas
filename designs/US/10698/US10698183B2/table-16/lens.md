# Wide-angle lens, 7 elements, 5.218 mm, f/1.46

- lens: US10698183B2/table-16
- source: US10698183B2
- example: Table 16, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.218
- f_number: 1.46
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 7 elements
and 6 aspheric surfaces. The focal length is 5.218 mm at f/1.46, with a half field of 60 degrees.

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
| 1 | 8.891 | 2.028 | 1.80139 / 45.5 | element 1, asphere |
| 2 | 3.308 | 2.593 | air | asphere |
| 3 | -6.264 | 2.731 | 1.95375 / 32.3 | element 2 |
| 4 | -8.835 | -0.325 | air |  |
| 5 | infinity | 1.761 | air | stop |
| 6 | 33.601 | 4.741 | 1.91082 / 35.3 | element 3 |
| 7 | -20.878 | 1.988 | air |  |
| 8 | infinity | 0.335 | air |  |
| 9 | 9.588 | 4.003 | 1.4971 / 81.6 | element 4, asphere |
| 10 | -13.99 | 0.105 | air | asphere |
| 11 | 262.809 | 0.632 | 1.84666 / 23.8 | element 5 |
| 12 | 7.735 | 3.674 | 1.4971 / 81.6 | element 6 |
| 13 | -14.486 | -0.5 | air |  |
| 14 | infinity | 2.22 | air |  |
| 15 | 9.173 | 2.519 | 1.58313 / 59.5 | element 7, asphere |
| 16 | 13.045 | 3.813 | air | asphere |
| 17 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.0805 | -2.17353E-03 | 8.6624E-06 | 2.08794E-06 | -8.0841E-08 | 1.01806E-09 |
| 2 | -0.8692 | -2.44249E-03 | -1.25315E-05 | 2.02207E-05 | -1.61188E-06 | 6.86824E-08 |
| 9 | 0 | -5.81662E-05 | -8.54969E-06 | 1.38246E-06 | -6.21286E-08 | 1.20294E-09 |
| 10 | 0 | 4.27312E-04 | -3.19596E-06 | 1.00664E-06 | -4.35215E-08 | 9.66803E-10 |
| 15 | 0 | -4.99928E-04 | -1.83522E-06 | 1.49723E-07 | -7.0203E-09 | 1.28914E-10 |
| 16 | 0 | -1.33728E-03 | 1.02292E-05 | -5.11577E-07 | 2.26827E-08 | -3.03228E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.218 | mm | 0.0209 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 60 deg | 4.032 | mm | 0.0806 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
