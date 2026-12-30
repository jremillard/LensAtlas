# Camera lens, 12 elements, 12.2 mm

- lens: US7215481B2/example-3
- source: US7215481B2
- example: Example 3, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.2
- f_number: not given
- half_field_deg: 41.56
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Taking lens, and imaging device incorporating
the same". It has 12 elements and 3 aspheric surfaces. The focal length is 12.2 mm, with a half
field of 41.56 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 41.56 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.7587 | 2 | 1.72916 / 54.68 | element 1 |
| 2 | 14.516 | 8.0114 | air |  |
| 3 | 21.4779 | 2.0509 | 1.51633 / 64.14 | element 2 |
| 4 | 10.7046 | 5.9987 | air | asphere |
| 5 | 34.2468 | 4.1207 | 1.69895 / 30.13 | element 3 |
| 6 | 60.1762 | 5.53502 | air |  |
| 7 | 41.0046 | 2 | 1.72916 / 54.68 | element 4 |
| 8 | 8.8714 | 5.8748 | 1.64769 / 33.79 | element 5 |
| 9 | 90.3027 | 1 | air |  |
| 10 | -22.7154 | 5.0119 | 1.69895 / 30.13 | element 6 |
| 11 | -8.5801 | 2.5582 | 1.801 / 34.97 | element 7 |
| 12 | -36.0826 | 0.8188 | air |  |
| 13 | 47.3492 | 3.7261 | 1.7725 / 49.6 | element 8 |
| 14 | -577.3278 | 1 | air |  |
| 15 | infinity | 4.509 | air | stop |
| 16 | -51.1868 | 1.5 | 1.80518 / 25.42 | element 9 |
| 17 | 30.58 | 4.936 | 1.48749 / 70.23 | element 10 |
| 18 | -81.0257 | 0.15 | air |  |
| 19 | 34.6262 | 6.6319 | 1.43875 / 94.93 | element 11, asphere |
| 20 | -21.7282 | 0.15 | air | asphere |
| 21 | -134.0324 | 5.7167 | 1.51633 / 64.14 | element 12 |
| 22 | -21.3461 | 30 | air |  |
| 23 | infinity | 4.2 | 1.51633 / 64.14 |  |
| 24 | infinity | 2.5037 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -0.9388 | -6.7494E-06 | -1.201E-07 | -1.1977E-09 |
| 19 | -6.0521 | -1.4568E-05 | 7.8521E-08 | -3.7664E-10 |
| 20 | 0 | 2.6936E-05 | 6.811E-08 | -1.5114E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.2 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 35.274 | mm | 0.141 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 14, 15, 22 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
