# Camera lens, 11 elements, 12.2 mm

- lens: US7215481B2/example-4
- source: US7215481B2
- example: Example 4, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.2
- f_number: not given
- half_field_deg: 41.57
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Taking lens, and imaging device incorporating
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 12.2 mm, with a half
field of 41.57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 41.57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.1466 | 2 | 1.72916 / 54.68 | element 1 |
| 2 | 14.9781 | 6.7472 | air |  |
| 3 | 19.4345 | 2 | 1.72916 / 54.68 | element 2 |
| 4 | 13.9731 | 2.7937 | air |  |
| 5 | 16.9952 | 2 | 1.497 / 81.54 | element 3 |
| 6 | 10.6814 | 11.90487 | air | asphere |
| 7 | 35.043 | 2 | 1.72916 / 54.68 | element 4 |
| 8 | 10.2257 | 6.7784 | 1.72825 / 28.46 | element 5 |
| 9 | -141.4052 | 4.6624 | air |  |
| 10 | -42.6858 | 4.009 | 1.60311 / 60.64 | element 6 |
| 11 | -10.1899 | 1.4 | 1.80518 / 25.42 | element 7 |
| 12 | -30.3384 | 2.87862 | air |  |
| 13 | infinity | 8.48326 | air | stop |
| 14 | -31.5466 | 1.5 | 1.801 / 34.97 | element 8 |
| 15 | 25.0509 | 4.5966 | 1.48749 / 70.23 | element 9 |
| 16 | -31.4552 | 0.15 | air |  |
| 17 | 49.5784 | 3.6959 | 1.497 / 81.54 | element 10 |
| 18 | -42.7447 | 0.15 | air | asphere |
| 19 | -415.3378 | 5.5499 | 1.72916 / 54.68 | element 11 |
| 20 | -22.6252 | 30 | air |  |
| 21 | infinity | 4.2 | 1.51633 / 64.14 |  |
| 22 | infinity | 2.4997 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -0.819 | -4.5482E-05 | -3.042E-07 | -1.0248E-09 |
| 18 | 0 | 2.8776E-05 | 1.2964E-08 | -1.8297E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.2 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 35.27 | mm | 0.141 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 12, 13, 20 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
