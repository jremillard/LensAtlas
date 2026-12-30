# Camera lens, 6 elements, 15.7 mm, f/3.27

- lens: US10845572B2/example-7
- source: US10845572B2
- example: Example 7, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.7
- f_number: 3.27
- half_field_deg: 42.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Imaging optical system, imaging device, and
portable information terminal device". It has 6 elements and 3 aspheric surfaces. The focal length
is 15.7 mm at f/3.27, with a half field of 42.3 degrees.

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
- Half field: 42.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.742 | 0.7 | 1.58313 / 59.38 | element 1 |
| 2 | 11.85 | 2.46 | air | asphere |
| 3 | -12.492 | 0.6 | 1.5927 / 35.31 | element 2 |
| 4 | 9.512 | 2.46 | 1.83481 / 42.72 | element 3 |
| 5 | -16.061 | 1.1 | air |  |
| 6 | infinity | 1.2 | air | stop |
| 7 | 10.604 | 2.97 | 1.83481 / 42.72 | element 4 |
| 8 | -7.496 | 0.5 | 1.6727 / 32.1 | element 5 |
| 9 | 12.03 | 1.43 | air |  |
| 10 | -14.261 | 1 | 1.9027 / 31 | element 6, asphere |
| 11 | -17.022 | 10.301 | air | asphere |
| 12 | infinity | 1.4 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.699637 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.71502E-04 | 9.04308E-06 | -6.14012E-07 | 5.78048E-08 | -2.15199E-09 | 3.93607E-11 |
| 10 | 0 | 5.77816E-04 | -3.98329E-06 | 0 | 0 | 0 | 0 |
| 11 | 5.29089 | 1.01998E-03 | 1.03128E-05 | -3.03249E-08 | 1.61176E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.7 | mm | 0.0628 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
