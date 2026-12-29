# Camera lens, 16 elements, 7.26 mm, f/2.8

- lens: US6594087B2/example-4
- source: US6594087B2
- example: Example 4, in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.26
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 16 elements and 3
aspheric surfaces. The focal length is 7.26 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.6544 | 2.6 | 1.84666 / 23.78 | element 1 |
| 2 | 54.5219 | 0.0918 | air |  |
| 3 | 55.1373 | 6.6789 | 1.60311 / 60.64 | element 2 |
| 4 | 170.0871 | 0.2 | air |  |
| 5 | 63.9518 | 5.5295 | 1.60311 / 60.64 | element 3 |
| 6 | 261.7938 | 1 | air |  |
| 7 | 135.9397 | 1.5 | 1.7725 / 49.6 | element 4 |
| 8 | 18.6691 | 7.1069 | air |  |
| 9 | -77.9436 | 1.3643 | 1.7725 / 49.6 | element 5 |
| 10 | 29.3916 | 3.6128 | air |  |
| 11 | -136.6311 | 2.6052 | 1.68893 / 31.07 | element 6, asphere |
| 12 | -93.2719 | 1.2 | 1.7725 / 49.6 | element 7 |
| 13 | 48.4132 | 0.15 | air |  |
| 14 | 40.2538 | 5.6753 | 1.68893 / 31.07 | element 8 |
| 15 | -41.2699 | 52.30556 | air |  |
| 16 | infinity | 20.23714 | air | stop |
| 17 | 20.58 | 3.1262 | 1.497 / 81.54 | element 9, asphere |
| 18 | -89.364 | 0.15 | air |  |
| 19 | 221.1623 | 3.2743 | 1.48749 / 70.23 | element 10 |
| 20 | -22.6962 | 1.0743 | 1.69895 / 30.13 | element 11 |
| 21 | -65.3546 | 3.72767 | air |  |
| 22 | -44.1685 | 2.2362 | 1.84666 / 23.78 | element 12 |
| 23 | -17.9114 | 0.9 | 1.51633 / 64.14 | element 13 |
| 24 | 19.1017 | 3.24286 | air |  |
| 25 | 26.6661 | 3.6847 | 1.497 / 81.54 | element 14, asphere |
| 26 | -34.1574 | 0.15 | air |  |
| 27 | 52.2108 | 4.2853 | 1.497 / 81.54 | element 15 |
| 28 | -14.7656 | 1.2 | 1.80518 / 25.42 | element 16 |
| 29 | -55.0799 | 4.69211 | air |  |
| 30 | infinity | 16 | 1.51633 / 64.14 |  |
| 31 | infinity | 1 | air |  |
| 32 | infinity | 2.6 | 1.54771 / 62.84 |  |
| 33 | infinity | 1 | air |  |
| 34 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 35 | infinity | 1.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 1.0139E-05 | 3.2872E-09 | -1.1023E-11 |
| 17 | 0 | -1.7036E-05 | -1.7437E-08 | 4.5946E-11 |
| 25 | 0 | 3.4248E-06 | 1.4711E-08 | 4.5298E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.25999 | mm | 0.029 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 15, 16, 21, 24, 29 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
