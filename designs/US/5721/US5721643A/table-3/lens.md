# Zoom lens, 6 elements, 30.8 mm, f/3.6

- lens: US5721643A/table-3
- source: US5721643A
- example: Table 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.8
- f_number: 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 4
aspheric surfaces. The focal length is 30.8 mm at f/3.6.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.929 | 3.3 | 1.834 / 37.34 | element 1 |
| 2 | -38.018 | 0.1 | air |  |
| 3 | 99.191 | 4.5 | 1.48749 / 70.44 | element 2 |
| 4 | -30.584 | 2.09 | air |  |
| 5 | 13.907 | 1.75 | 1.84666 / 23.82 | element 3, asphere |
| 6 | 12.046 | 1.95 | air | asphere |
| 7 | -68.673 | 6.65 | 1.48749 / 70.44 | element 4 |
| 8 | -10.86 | 15.094 | air |  |
| 9 | -36.743 | 3.8 | 1.5834 / 30.23 | element 5, asphere |
| 10 | -15.74 | 1.65 | air | asphere |
| 11 | -10.902 | 0.8 | 1.8042 / 46.5 | element 6 |
| 12 | -15603.054 | 5.572179 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.2384E-04 | -4.9649E-06 | 5.9053E-10 | 2.4701E-10 | -2.2903E-11 |
| 6 | 0 | -4.7795E-05 | -7.6169E-06 | 9.4915E-08 | -1.5989E-09 | -1.8444E-11 |
| 9 | 0 | 4.2957E-04 | 1.3641E-05 | -2.1337E-07 | 2.6746E-09 | -2.6053E-11 |
| 10 | 0 | 2.4716E-04 | -1.5897E-06 | 2.3561E-07 | 6.6586E-11 | -1.1542E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.8 | mm | 0.123 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
