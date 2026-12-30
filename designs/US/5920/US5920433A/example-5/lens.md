# Camera lens, 9 elements, 21.86 mm, f/1.35

- lens: US5920433A/example-5
- source: US5920433A
- example: Example 5, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.86
- f_number: 1.35
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Large relative aperture telecentric lens".
It has 9 elements and 2 aspheric surfaces. The focal length is 21.86 mm at f/1.35, with a half field
of 39.7 degrees.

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
- Half field: 39.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.441 | 3.2 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 29.261 | 21.27 | air |  |
| 3 | 67.896 | 2 | 1.60311 / 60.7 | element 2 |
| 4 | 24.641 | 21.56 | air |  |
| 5 | 55.696 | 4.67 | 1.84666 / 23.8 | element 3 |
| 6 | 225.731 | 15.35 | air |  |
| 7 | -270.587 | 5.27 | 1.834 / 37.2 | element 4 |
| 8 | -45.202 | 11.75 | air |  |
| 9 | -28.818 | 2.5 | 1.84666 / 23.8 | element 5 |
| 10 | 53.053 | 15.62 | 1.6968 / 55.5 | element 6 |
| 11 | -40.035 | 0.25 | air |  |
| 12 | 47.476 | 15.72 | 1.60311 / 60.7 | element 7 |
| 13 | -189.244 | 17.93 | air |  |
| 14 | 45.871 | 9 | 1.49171 / 57.4 | element 8, asphere |
| 15 | -81.095 | 3.81 | air |  |
| 16 | -38.326 | 2.5 | 1.51633 / 64.2 | element 9 |
| 17 | -250.55 | 13.608595 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -1.0595 | 2.73919E-06 | -5.58766E-10 | 4.81445E-13 |
| 14 | -0.410766 | -3.88384E-06 | 7.61938E-10 | -4.40278E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.85975 | mm | 0.0874 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Corrected on 2026-12-30: the Abbe number of surface 12 is 60.7, not 50.7. The patent prints 50.7.
  The other lenses of this patent print 60.7 for the same index. Of 966 patents in LensAtlas with
  this index, 957 print an Abbe number within 0.25 of 60.7. The focus for blue and red light (486
  and 656 nm) then differs by 0.21 % of the focal length instead of 0.67 %.
