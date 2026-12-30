# Camera lens, 8 elements, 5.99 mm, f/1.99

- lens: US7869143B2/example-1
- source: US7869143B2
- example: Example 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- f_number: 1.99
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd from the patent "Imaging optical system, camera apparatus, and
personal digital assistant". It has 8 elements and 3 aspheric surfaces. The focal length is 5.99 mm
at f/1.99, with a half field of 39.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.082 | 1.2 | 1.43875 / 94.94 | element 1 |
| 2 | 6.7 | 2 | air |  |
| 3 | 11.715 | 1.2 | 1.51633 / 64.06 | element 2 |
| 4 | 5 | 10.95 | air | asphere |
| 5 | 17.371 | 1.65 | 1.6935 / 53.18 | element 3 |
| 6 | -33.957 | 3.81 | air | asphere |
| 7 | infinity | 4.19 | air | stop |
| 8 | 27.431 | 2.24 | 1.43875 / 94.94 | element 4 |
| 9 | -9 | 1 | 1.71736 / 29.52 | element 5 |
| 10 | -18.032 | 0.2 | air |  |
| 11 | 20.912 | 1 | 1.71736 / 29.52 | element 6 |
| 12 | 8.886 | 2.34 | 1.603 / 65.44 | element 7 |
| 13 | -82.844 | 3.45 | air |  |
| 14 | 21.208 | 1.25 | 1.51633 / 64.06 | element 8, asphere |
| 15 | 132.896 | 5.37 | air |  |
| 16 | infinity | 1.24 | 1.5 / 64 |  |
| 17 | infinity | 0.899901 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.82391 | 8.44238E-05 | -1.00402E-05 | 2.96784E-07 | -1.02358E-08 |
| 6 | 0 | 3.19453E-05 | -1.90098E-06 | 1.5952E-07 | -4.45055E-09 |
| 14 | -26.92849 | -1.76448E-05 | -8.17352E-06 | 0 | -1.17272E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.024 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 7, 13, 15 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
