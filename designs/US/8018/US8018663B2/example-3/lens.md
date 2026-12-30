# Camera lens, 8 elements, 6 mm, f/1.95

- lens: US8018663B2/example-3
- source: US8018663B2
- example: Example 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 1.95
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Image forming lens, camera and portable
information terminal". It has 8 elements and 3 aspheric surfaces. The focal length is 6 mm at
f/1.95, with a half field of 39.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.824 | 1.2 | 1.48749 / 70.24 | element 1 |
| 2 | 6.6 | 2.27 | air |  |
| 3 | 11.856 | 1.28 | 1.51633 / 64.06 | element 2 |
| 4 | 5 | 11.53 | air | asphere |
| 5 | 18.323 | 1.81 | 1.6935 / 53.18 | element 3 |
| 6 | -26.515 | 4.31 | air | asphere |
| 7 | infinity | 4.61 | air | stop |
| 8 | 43.943 | 1.99 | 1.497 / 81.54 | element 4 |
| 9 | -9 | 1 | 1.74077 / 27.79 | element 5 |
| 10 | -32.779 | 0.2 | air |  |
| 11 | 19.707 | 1 | 1.69895 / 30.13 | element 6 |
| 12 | 9.972 | 2.28 | 1.603 / 65.44 | element 7 |
| 13 | -36.934 | 2.87 | air |  |
| 14 | 15.45 | 1.26 | 1.51633 / 64.06 | element 8, asphere |
| 15 | 37.405 | 6.03 | air |  |
| 16 | infinity | 1.24 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.597608 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.82391 | 7.26169E-05 | -5.10959E-06 | 4.38244E-08 | -6.967612E-09 |
| 6 | 0 | 2.05935E-05 | -1.04777E-06 | 8.84156E-08 | -2.25119E-09 |
| 14 | -26.92849 | 5.11073E-04 | -2.92185E-05 | 7.49033E-07 | -1.0628E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
