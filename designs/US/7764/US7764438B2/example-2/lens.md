# Zoom lens, 8 elements, 6.61 mm, f/3.44

- lens: US7764438B2/example-2
- source: US7764438B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.61
- f_number: 3.44
- half_field_deg: 32.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 8 elements and 6 aspheric surfaces. The focal length is 6.61 mm at f/3.44,
with a half field of 32.77 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.765 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.131 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 16.243 | 3.25 | 1.497 / 81.54 | element 2 |
| 3 | -31.28 | 0.527 | air | asphere |
| 4 | -20.143 | 0.8 | 1.8061 / 40.88 | element 3, asphere |
| 5 | 5.121 | 1.027 | air | asphere |
| 6 | 6.603 | 1.762 | 1.92286 / 18.9 | element 4 |
| 7 | 11.07 | 11.42 | air |  |
| 8 | infinity | 0.1 | air | stop |
| 9 | 4.877 | 1.91 | 1.56384 / 60.67 | element 5, asphere |
| 10 | -28.445 | 0.1 | air | asphere |
| 11 | 10.231 | 1.66 | 1.883 / 40.76 | element 6 |
| 12 | -7.561 | 0.7 | 1.69895 / 30.13 | element 7 |
| 13 | 3.556 | 0.8 | air |  |
| 14 | infinity | 5.432 | air |  |
| 15 | 11.784 | 2.4 | 1.51633 / 64.14 | element 8, asphere |
| 16 | -39.468 | 1.299 | air |  |
| 17 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.43788E-05 | 4.33169E-08 | -3.14573E-09 | 3.63435E-11 |
| 4 | 0 | -3.7482E-05 | 1.64482E-05 | -5.4184E-07 | 6.88617E-09 |
| 5 | -0.192 | -3.30754E-04 | 2.71844E-05 | -1.30015E-06 | 3.47164E-08 |
| 9 | 0.281 | -6.27098E-04 | 6.31717E-05 | -7.08095E-06 | 1.82784E-06 |
| 10 | 0 | 1.68212E-03 | 1.68169E-04 | -2.07636E-05 | 4.64627E-06 |
| 15 | 1.426 | 3.60839E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.61 | mm | 0.0264 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 7, 14, 16 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
