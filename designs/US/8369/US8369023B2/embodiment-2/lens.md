# Camera lens, 10 elements, 4.38 mm, f/3.26

- lens: US8369023B2/embodiment-2
- source: US8369023B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.38
- f_number: 3.26
- half_field_deg: 20.84
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Lens system and image capturing
device having the same". It has 10 elements and 6 aspheric surfaces. The focal length is 4.38 mm at
f/3.26, with a half field of 20.84 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.841 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.422 | 0.9 | 1.931046 / 21.9041 | element 1 |
| 2 | 17.154 | 2.73 | 1.497601 / 81.4466 | element 2 |
| 3 | 56.05 | 0.1 | air |  |
| 4 | 26.563 | 1.89 | 1.821618 / 45.1887 | element 3 |
| 5 | 91 | 0.594 | air |  |
| 6 | 94.751 | 0.6 | 1.873083 / 40.8521 | element 4 |
| 7 | 6.046 | 2.69 | air |  |
| 8 | -76.812 | 0.61 | 1.79876 / 47.2795 | element 5, asphere |
| 9 | 8.596 | 0.27 | air | asphere |
| 10 | 9.764 | 1.66 | 1.92286 / 20.8804 | element 6 |
| 11 | 95.084 | 13.705 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 4.644 | 1.54 | 1.579702 / 60.2527 | element 7, asphere |
| 14 | -14.698 | 0.1 | air | asphere |
| 15 | 5.63 | 1.14 | 1.651626 / 58.4018 | element 8 |
| 16 | 8.875 | 0.45 | 1.856598 / 24.7347 | element 9 |
| 17 | 3.205 | 4.268 | air |  |
| 18 | 49.377 | 1.71 | 1.49706 / 81.5914 | element 10, asphere |
| 19 | -11.633 | 3.178 | air | asphere |
| 20 | infinity | 0.3 | 1.516798 / 64.1983 |  |
| 21 | infinity | 0.3 | air |  |
| 22 | infinity | 0.5 | 1.516798 / 64.1983 |  |
| 23 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -50 | -2.060463E-03 | 1.216407E-04 | -2.701659E-06 | 1.605631E-08 |
| 9 | -6.61109 | -9.372677E-04 | 1.074454E-04 | -2.192468E-06 | 0 |
| 13 | -0.92312 | 2.542013E-04 | -1.709538E-05 | 1.210068E-05 | -2.86037E-07 |
| 14 | -9.33196 | 5.287963E-04 | -1.292466E-05 | 1.078911E-05 | 0 |
| 18 | -2.26545 | 4.565649E-05 | 0 | 0 | 0 |
| 19 | -10.8915 | -3.893052E-04 | -4.814758E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.38 | mm | 0.0175 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 11, 17, 19 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
