# Camera lens, 8 elements, 5.98 mm, f/2.03

- lens: US7869143B2/example-2
- source: US7869143B2
- example: Example 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 5.98
- f_number: 2.03
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd from the patent "Imaging optical system, camera apparatus, and
personal digital assistant". It has 8 elements and 3 aspheric surfaces. The focal length is 5.98 mm
at f/2.03, with a half field of 39.3 degrees. The table gives it focused at infinity and at 2 near
distances, to a magnification of -0.045.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d7 | d13 | d15 |
|---|---|---|---|---|
| 1 | infinity | 3.96 | 3.42 | 5.52 |
| 2 | 300 | 3.8 | 3.58 | 5.52 |
| 3 | 125 | 3.6 | 3.71 | 5.59 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.355 | 1.2 | 1.43875 / 94.94 | element 1 |
| 2 | 6.7 | 2.29 | air |  |
| 3 | 13.832 | 1.2 | 1.51633 / 64.06 | element 2 |
| 4 | 5 | 9.48 | air | asphere |
| 5 | 18.805 | 1.79 | 1.6935 / 53.18 | element 3 |
| 6 | -27.648 | 4.99 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | 26.537 | 2.19 | 1.43875 / 94.94 | element 4 |
| 9 | -9 | 1 | 1.71736 / 29.52 | element 5 |
| 10 | -20.855 | 0.2 | air |  |
| 11 | 23.697 | 1 | 1.71736 / 29.52 | element 6 |
| 12 | 10.43 | 2.39 | 1.603 / 65.44 | element 7 |
| 13 | -28.971 | d13 | air |  |
| 14 | 15.605 | 1.21 | 1.51633 / 64.06 | element 8, asphere |
| 15 | 33.725 | d15 | air |  |
| 16 | infinity | 1.24 | 1.5 / 64 |  |
| 17 | infinity | 0.898758 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.82391 | 3.31963E-05 | -2.95366E-06 | -1.27633E-07 | -1.85327E-09 |
| 6 | 0 | 2.42187E-05 | -1.63597E-06 | 1.14965E-07 | -2.86332E-09 |
| 14 | -26.92849 | 4.83215E-04 | -2.95824E-05 | 7.23757E-07 | -1.04774E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.98 | mm | 0.0239 | printed | lens table of Example 2 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 0.89876 | mm | 0.05 | printed | lens table of Example 2 in text.md |
| image_3 | paraxial image behind the last surface | position 3 | 0.89876 | mm | 0.05 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 7, 13, 15 of the patent change with the object distance. The table gives
  all printed settings.
