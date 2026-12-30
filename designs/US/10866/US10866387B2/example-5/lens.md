# Camera lens, 5 elements, 5.52 mm, f/1.6

- lens: US10866387B2/example-5
- source: US10866387B2
- example: Example 5, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.52
- f_number: 1.6
- half_field_deg: 34.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Imaging optical system and imaging apparatus".
It has 5 elements and one aspheric surface. The focal length is 5.52 mm at f/1.6, with a half field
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
| 1 | -16 | 0.75 | 1.51633 / 64.14 | element 1 |
| 2 | 4.477 | 0.82 | air |  |
| 3 | 6.34 | 1.6 | 1.95906 / 17.47 | element 2 |
| 4 | 18.65 | 0.5 | air |  |
| 5 | infinity | 0.91 | air | stop |
| 6 | -4.627 | 0.81 | 1.84666 / 23.78 | element 3 |
| 7 | 5.535 | 2.64 | 1.72 / 43.69 | element 4 |
| 8 | -5.535 | 0.15 | air |  |
| 9 | 7.033 | 2.74 | 1.53775 / 74.7 | element 5, asphere |
| 10 | -7.98 | 7.755 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 12 | infinity | 0.500231 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 9 | 0 | -9.15169E-04 | -6.14529E-05 | 2.02861E-05 | -3.34745E-06 | 2.61322E-07 | -7.73403E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.52 | mm | 0.0221 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
