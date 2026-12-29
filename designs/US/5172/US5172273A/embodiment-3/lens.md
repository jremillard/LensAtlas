# Camera lens, 15 elements, 24.8 mm, f/4.6

- lens: US5172273A/embodiment-3
- source: US5172273A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.8
- f_number: 4.6
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 15 elements
and 3 aspheric surfaces. The focal length is 24.8 mm at f/4.6, with a half field of 41.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.696 | 1.85 | 1.834 / 37.16 | element 1 |
| 2 | 24.97 | 7.627 | air | asphere |
| 3 | 7327.97 | 4.452 | 1.5927 / 35.29 | element 2 |
| 4 | -81.98 | 14.033 | air |  |
| 5 | 72 | 5.85 | 1.603 / 65.48 | element 3 |
| 6 | -42.852 | 0.98 | air |  |
| 7 | -29.2728 | 1.45 | 1.83481 / 42.72 | element 4 |
| 8 | 18.566 | 0.5394 | air |  |
| 9 | 21.865 | 4.25 | 1.80518 / 25.43 | element 5 |
| 10 | -88.367 | 0.946 | air |  |
| 11 | -76.878 | 1.7 | 1.83481 / 42.72 | element 6 |
| 12 | 559.785 | 3.3558 | air |  |
| 13 | 47.763 | 2.2 | 1.65128 / 38.25 | element 7 |
| 14 | -38.0844 | 0.363 | air | asphere |
| 15 | infinity | 7.172 | air | stop |
| 16 | -70.046 | 1.25 | 1.834 / 37.16 | element 8 |
| 17 | 23.879 | 4.85 | 1.50743 / 75.95 | element 9 |
| 18 | -20.675 | 0.1 | air |  |
| 19 | -1305.79 | 3.25 | 1.81554 / 44.36 | element 10 |
| 20 | -25.372 | 0.9606 | air |  |
| 21 | -17.123 | 1.25 | 1.7847 / 26.22 | element 11 |
| 22 | -127.063 | 0.1 | air |  |
| 23 | 205.755 | 5.5 | 1.603 / 65.48 | element 12 |
| 24 | -20.936 | 14.898 | air |  |
| 25 | -66.813 | 4.15 | 1.84666 / 23.78 | element 13 |
| 26 | -25.619 | 1.8096 | air |  |
| 27 | -21.4414 | 1.85 | 1.81554 / 44.36 | element 14, asphere |
| 28 | 23.573 | 3.25 | 1.80207 / 30.2 | element 15 |
| 29 | 45.16 | 9.871941 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.3861E-07 | -1.434E-09 | -1.872E-12 | -1.0144E-14 |
| 14 | 0 | 3.3955E-06 | 1.0323E-08 | -1.4099E-09 | 1.1055E-11 |
| 27 | 0 | 6.395E-06 | -3.989E-08 | 2.6623E-10 | -7.1277E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.8 | mm | 0.0992 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 15, 24 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
