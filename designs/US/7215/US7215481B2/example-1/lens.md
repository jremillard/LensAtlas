# Camera lens, 11 elements, 12.55 mm

- lens: US7215481B2/example-1
- source: US7215481B2
- example: Example 1, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.55
- f_number: not given
- half_field_deg: 40.77
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Taking lens, and imaging device incorporating
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 12.55 mm, with a half
field of 40.77 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.77 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.6504 | 4 | 1.7725 / 49.6 | element 1 |
| 2 | 14.0282 | 22.94977 | air | asphere |
| 3 | 79.9189 | 2 | 1.804 / 46.57 | element 2 |
| 4 | 20.1501 | 1.5 | air |  |
| 5 | 41.1144 | 7.2206 | 1.54814 / 45.79 | element 3 |
| 6 | -12.9519 | 2 | 1.7725 / 49.6 | element 4 |
| 7 | 312.8052 | 0.15 | air |  |
| 8 | 55.6171 | 7.8101 | 1.80518 / 25.42 | element 5 |
| 9 | -42.3338 | 7.34522 | air |  |
| 10 | infinity | 3.83282 | air | stop |
| 11 | -60.8936 | 2 | 1.80518 / 25.42 | element 6 |
| 12 | 210.3818 | 2 | air |  |
| 13 | -103.2315 | 3.4446 | 1.788 / 47.37 | element 7 |
| 14 | -43.3899 | 0.3248 | air | asphere |
| 15 | 355.8635 | 5.9879 | 1.497 / 81.54 | element 8 |
| 16 | -38.2367 | 0.15 | air |  |
| 17 | -447.6224 | 5.4317 | 1.60311 / 60.64 | element 9 |
| 18 | -40.0638 | 0.15 | air |  |
| 19 | -283.3681 | 2 | 1.80518 / 25.42 | element 10 |
| 20 | 35.6465 | 9.0405 | 1.60311 / 60.64 | element 11 |
| 21 | -33.7007 | 30 | air |  |
| 22 | infinity | 4.2 | 1.51633 / 64.14 |  |
| 23 | infinity | 2.5069 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.9181 | 2.2158E-05 | 1.727E-08 | 1.0768E-10 | 0 |
| 14 | -2.876 | 9.1181E-06 | 1.1697E-08 | -3.2446E-12 | 2.1853E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.55 | mm | 0.0502 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 35.277 | mm | 0.141 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 2, 9, 10, 21 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
