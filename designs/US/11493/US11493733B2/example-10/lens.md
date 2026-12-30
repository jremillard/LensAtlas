# Camera lens, 8 elements, 3.94 mm

- lens: US11493733B2/example-10
- source: US11493733B2
- example: Example 10, in text.md
- type: camera lens
- elements: 8
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- f_number: not given
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens assembly".
It has 8 elements with spherical surfaces only. The focal length is 3.94 mm, with a half field of
35.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0588 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 35.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8571 | 0.6894 | 1.55 / 56.1 | element 1, conic |
| 2 | 12.1686 | 0.1176 | air | conic |
| 3 | 11.0595 | 0.23 | 1.67 / 20.4 | element 2, conic |
| 4 | 3.9328 | 0.0473 | air | conic |
| 5 | 3.4032 | 0.23 | 1.67 / 20.4 | element 3, conic |
| 6 | 3.3358 | 0.2117 | air | conic |
| 7 | 8.8654 | 0.4489 | 1.55 / 56.1 | element 4, conic |
| 8 | -9.2581 | 0.1321 | air | conic |
| 9 | 32.791 | 0.2302 | 1.67 / 20.4 | element 5, conic |
| 10 | 13.3388 | 0.1659 | air | conic |
| 11 | -368.672 | 0.2999 | 1.67 / 20.4 | element 6, conic |
| 12 | 3525.728 | 0.1434 | air | conic |
| 13 | -18634 | 0.446 | 1.55 / 56.1 | element 7, conic |
| 14 | -1.7949 | 0.3663 | air | conic |
| 15 | -3.32 | 0.2748 | 1.54 / 55.7 | element 8, conic |
| 16 | 1.6106 | 0.2317 | air | conic |
| 17 | infinity | 0.11 | 1.52 / 64.2 |  |
| 18 | infinity | 0.4845 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.1185 |
| 2 | 0.04 |
| 3 | 16.8044 |
| 4 | -7.7589 |
| 5 | -14.5382 |
| 6 | -2.9412 |
| 7 | 63.9173 |
| 8 | 70.7382 |
| 9 | -99 |
| 10 | 11.9305 |
| 11 | -99 |
| 12 | -99 |
| 13 | 99 |
| 14 | -12.3815 |
| 15 | -1.1266 |
| 16 | -11.3881 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.0158 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
