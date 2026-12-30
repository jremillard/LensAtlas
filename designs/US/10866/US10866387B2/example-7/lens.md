# Camera lens, 5 elements, 5.53 mm, f/1.6

- lens: US10866387B2/example-7
- source: US10866387B2
- example: Example 7, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.53
- f_number: 1.6
- half_field_deg: 34.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Imaging optical system and imaging apparatus".
It has 5 elements and 2 aspheric surfaces. The focal length is 5.53 mm at f/1.6, with a half field
of 34.8 degrees.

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
- Half field: 34.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.833 | 0.75 | 1.60562 / 43.71 | element 1 |
| 2 | 5.555 | 1.05 | air |  |
| 3 | 9.028 | 2.02 | 2.1042 / 17.02 | element 2 |
| 4 | 139.933 | 1 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | -5.078 | 0.9 | 1.92286 / 18.9 | element 3 |
| 7 | 34.127 | 0.3 | air |  |
| 8 | 30.853 | 2.08 | 1.7725 / 49.6 | element 4 |
| 9 | -6.452 | 0.16 | air |  |
| 10 | 7.42 | 2.33 | 1.55332 / 71.68 | element 5, asphere |
| 11 | -9.581 | 7.79 | air | asphere |
| 12 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.500381 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 10 | 0 | -3.92559E-04 | -1.01625E-04 | 2.3857E-05 | -3.02537E-06 | 2.0036E-07 | -5.27476E-09 |
| 11 | 0 | 5.33338E-04 | -7.25276E-06 | 8.72524E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.53 | mm | 0.0221 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
