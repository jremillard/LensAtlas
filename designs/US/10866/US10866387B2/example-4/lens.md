# Camera lens, 6 elements, 6.02 mm, f/1.6

- lens: US10866387B2/example-4
- source: US10866387B2
- example: Example 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.02
- f_number: 1.6
- half_field_deg: 32.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Imaging optical system and imaging apparatus".
It has 6 elements and one aspheric surface. The focal length is 6.02 mm at f/1.6, with a half field
of 32.4 degrees.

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
- Half field: 32.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.673 | 0.75 | 1.51633 / 64.14 | element 1 |
| 2 | 6.551 | 0.6 | air |  |
| 3 | 8.016 | 1.6 | 1.95906 / 17.47 | element 2 |
| 4 | 44.256 | 0.5 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | -6.111 | 1 | 1.84666 / 23.78 | element 3 |
| 7 | 6.966 | 3.46 | 1.7725 / 49.6 | element 4 |
| 8 | -6.966 | 0.15 | air |  |
| 9 | 7.045 | 2.98 | 1.59201 / 67.02 | element 5, asphere |
| 10 | -9.753 | 0.8 | 1.6398 / 34.47 | element 6 |
| 11 | -16.577 | 7.43 | air |  |
| 12 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.499965 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 9 | 0 | -3.69067E-04 | -6.12964E-05 | 1.26636E-05 | -1.44535E-06 | 8.06838E-08 | -1.75019E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.02 | mm | 0.0241 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
