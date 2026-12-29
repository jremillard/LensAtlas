# Zoom lens, 12 elements, 1 to 1.2 mm, f/1.51 to 1.71

- lens: US9772477B2/example-1
- source: US9772477B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.2
- f_number: 1.51 to 1.71
- half_field_deg: 28.8 to 24.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 12 elements and 4 aspheric surfaces. The focal length is 1 to 1.2 mm at
f/1.51 to 1.71, with a half field of 28.8 to 24.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.51 | 28.8 | 0.3582 | 0.8111 | 0.0866 | 0.0223 | 0.0003 |
| 2 | 1.13 | 1.62 | 25.6 | 0.181 | 0.6681 | 0.2642 | 0.165 | 0.000262 |
| 3 | 1.2 | 1.71 | 24.2 | 0.104 | 0.5827 | 0.3573 | 0.2342 | 0.000308 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.2202 | 0.0783 | 1.62299 / 58.12 | element 1 |
| 2 | 0.9442 | 0.5033 | air |  |
| 3 | -2.8876 | 0.0661 | 1.497 / 81.61 | element 2 |
| 4 | 2.1235 | 0.1356 | air |  |
| 5 | 18.2662 | 0.1713 | 1.53158 / 55.08 | element 3, asphere |
| 6 | -51.8224 | d6 | air | asphere |
| 7 | 3.5354 | 0.2355 | 1.8061 / 33.27 | element 4 |
| 8 | -5.7521 | 0.0098 | air |  |
| 9 | 2.3895 | 0.4181 | 1.834 / 37.16 | element 5 |
| 10 | -1.7168 | 0.0661 | 1.80518 / 25.42 | element 6 |
| 11 | 9.3623 | d11 | air |  |
| 12 | 1.7021 | 0.1606 | 1.48749 / 70.44 | element 7 |
| 13 | -10.2828 | d13 | air |  |
| 14 | 4.6877 | 0.0636 | 1.68893 / 31.08 | element 8, asphere |
| 15 | 1.0666 | 0.2976 | air | asphere |
| 16 | -0.7477 | 0.0519 | 1.74077 / 27.79 | element 9 |
| 17 | 3.586 | 0.3304 | 1.497 / 81.61 | element 10 |
| 18 | -0.9872 | 0.0098 | air |  |
| 19 | 45.1162 | 0.3118 | 1.717 / 47.93 | element 11 |
| 20 | -1.3328 | d20 | air |  |
| 21 | 3.8792 | 0.2085 | 1.83481 / 42.72 | element 12 |
| 22 | -5.2105 | 0.3967 | air |  |
| 23 | infinity | 1.4107 | 1.51633 / 64.14 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 3.3816672E-03 | 2.3045639E-01 | -7.5055326E-02 | 2.8479138E-01 | -5.8383875E+00 | 4.4903549E+01 | -1.9316556E+02 |
| 6 | 0 | 7.3593434E-03 | 1.3462782E-01 | -1.7301691E-01 | -1.9597633E-01 | 7.263626E+00 | -4.5426413E+01 | 1.6645795E+02 |
| 14 | 0 | 0 | 6.9248565E-02 | -2.8275927E-02 | -3.339913E+00 | 1.7465848E+00 | 8.3781416E+00 | -5.7857765E+00 |
| 15 | 0 | 0 | 2.220988E-01 | 3.3733114E-01 | -3.9261172E+00 | -4.55948E-01 | 1.2994305E+01 | -9.0275389E-01 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 5 | 5.4538148E+02 | -1.0878443E+03 | 1.5695423E+03 | -1.6142971E+03 | 1.1189478E+03 | -4.6348912E+02 | 8.5442528E+01 |
| 6 | -4.2693156E+02 | 8.0270043E+02 | -1.1003679E+03 | 1.0598266E+03 | -6.7344018E+02 | 2.5299006E+02 | -4.2907938E+01 |
| 14 | -4.9916561E+00 | 0 | 0 | 0 | 0 | 0 | 0 |
| 15 | -1.7301359E+01 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 1.13 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 1.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field,
  thicknesses, distance to the image.
