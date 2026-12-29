# Zoom lens, 9 elements, 5 mm, f/3.06

- lens: US6069743A/example-7
- source: US6069743A
- example: Example 7, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 3.06
- half_field_deg: 32.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 4
aspheric surfaces. The focal length is 5 mm at f/3.06, with a half field of 32.83 degrees.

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
- Half field: 32.83 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.51633 / 64.14 |  |
| 2 | infinity | 1 | air |  |
| 3 | 106.25102 | 0 | air | asphere |
| 4 | 106.25555 | 1.4 | 1.84666 / 23.78 | element 1 |
| 5 | 34.45 | 5.7 | 1.72 / 43.69 | element 2 |
| 6 | -194.976 | 0.15 | air |  |
| 7 | 27.039 | 3.6 | 1.72916 / 54.68 | element 3 |
| 8 | 68.646 | 1 | air |  |
| 9 | 57.821 | 0.9 | 1.83481 / 42.72 | element 4 |
| 10 | 8.6 | 4 | air |  |
| 11 | -14.749 | 0.9 | 1.62041 / 60.29 | element 5 |
| 12 | 11.056 | 2.5 | 1.84666 / 23.78 | element 6 |
| 13 | 161.494 | 24.646 | air | asphere |
| 14 | infinity | 1.6 | air | stop |
| 15 | 10.593 | 2.5 | 1.48749 / 70.23 | element 7, asphere |
| 16 | 40.143 | 5.509 | air |  |
| 17 | 10.2 | 0.9 | 1.84666 / 23.78 | element 8 |
| 18 | 5.734 | 8.4 | 1.72916 / 54.68 | element 9 |
| 19 | 100.987 | 4.319 | air | asphere |
| 20 | infinity | 2 | 1.54771 / 62.84 |  |
| 21 | infinity | 1 | air |  |
| 22 | infinity | 1 | 1.51633 / 64.14 |  |
| 23 | infinity | 1.007372 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.62056E-10 | 9.86207E-15 | 9.87197E-17 | 2.7731E-08 |
| 13 | 0 | -8.7683E-06 | 1.6478E-06 | -1.5548E-08 | 2.7731E-08 |
| 15 | 0 | -1.1721E-04 | 8.4083E-06 | -7.7893E-07 | 2.7731E-08 |
| 19 | 0 | 4.1993E-04 | 5.0707E-06 | -2.9778E-07 | 6.336E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8, 13, 14, 16, 19 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
