# Zoom lens, 12 elements, 5.77 to 65.23 mm, f/2.88 to 4.33

- lens: US7688519B2/example-4
- source: US7688519B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.77 to 65.23
- f_number: 2.88 to 4.33
- half_field_deg: 31.8 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 3 aspheric surfaces. The focal length is 5.77 to 65.23
mm at f/2.88 to 4.33, with a half field of 31.8 to 3.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d22 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.77 | 2.88 | 31.8 | 1.02 | 11.76 | 3.15 | 6.48 | 6.59 | 0.489446 |
| 2 | 12.16 | not given | not given | 6.54 | 4.39 | 2.21 | 10.68 | 10.7 | 0.48019 |
| 3 | 65.23 | 4.33 | 3.1 | 19.19 | 1.3 | 1.29 | 21.79 | 3.59 | 0.475392 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.868 | 1.3 | 1.805181 / 25.4 | element 1 |
| 2 | 19.946 | 4.4 | 1.496999 / 81.5 | element 2 |
| 3 | 999.269 | 0.15 | air |  |
| 4 | 22.877 | 2.6 | 1.603112 / 60.6 | element 3 |
| 5 | 87.587 | d5 | air |  |
| 6 | -50.727 | 0.65 | 1.882997 / 40.8 | element 4, asphere |
| 7 | 7.405 | 2.4 | air |  |
| 8 | infinity | 8.8 | 2.0033 / 28.3 |  |
| 9 | infinity | 0.09 | air |  |
| 10 | 90.986 | 0.55 | 1.772499 / 49.6 | element 5 |
| 11 | 10.129 | 0.28 | air |  |
| 12 | 10.007 | 1.45 | 1.92286 / 18.9 | element 6 |
| 13 | 22.813 | d13 | air |  |
| 14 | infinity | 0.8 | air | stop |
| 15 | 27.715 | 1 | 1.772499 / 49.6 | element 7, asphere |
| 16 | 26.481 | d16 | air |  |
| 17 | 8.261 | 2.5 | 1.693501 / 53.2 | element 8, asphere |
| 18 | -69.979 | 2.92 | air |  |
| 19 | 28.911 | 0.55 | 1.84666 / 23.9 | element 9 |
| 20 | 7.357 | 0.79 | air |  |
| 21 | 29.398 | 1.2 | 1.603112 / 60.6 | element 10 |
| 22 | -28.992 | d22 | air |  |
| 23 | 18.549 | 2.7 | 1.603112 / 60.6 | element 11 |
| 24 | -16.317 | 0.3 | air |  |
| 25 | -19.493 | 0.55 | 1.92286 / 18.9 | element 12 |
| 26 | -33.893 | d26 | air |  |
| 27 | infinity | 2 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -1.74717 | 1.57117E-04 | -1.12064E-06 | -2.40064E-08 | 1.03911E-09 | -1.10285E-11 |
| 15 | -79.8741 | 5.96282E-04 | -2.05798E-05 | -4.47065E-08 | 3.4237E-08 | 0 |
| 17 | -0.386722 | -2.50568E-04 | 1.24985E-06 | 3.84261E-07 | -2.34063E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.77 | mm | 0.0231 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 12.16 | mm | 0.0486 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 65.23 | mm | 0.261 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- d5 of position 2 is printed as 5.54. Taken as 6.54: only then the focal length is 12.16 mm as
  printed (11.51 mm with 5.54) and the image stays in place.
