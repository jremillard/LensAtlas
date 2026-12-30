# Camera lens, 8 elements, 3.9 mm

- lens: US11493733B2/example-7
- source: US11493733B2
- example: Example 7, in text.md
- type: camera lens
- elements: 8
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: not given
- half_field_deg: 36.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens assembly".
It has 8 elements with spherical surfaces only. The focal length is 3.9 mm, with a half field of
36.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.081 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 36.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8456 | 0.6537 | 1.55 / 56.1 | element 1, conic |
| 2 | 13.4064 | 0.162 | air | conic |
| 3 | -491.801 | 0.235 | 1.67 / 20.4 | element 2, conic |
| 4 | 9.4386 | 0.035 | air | conic |
| 5 | 5.3846 | 0.23 | 1.67 / 20.4 | element 3, conic |
| 6 | 3.9481 | 0.2115 | air | conic |
| 7 | 9.9285 | 0.3904 | 1.55 / 56.1 | element 4, conic |
| 8 | -9.9856 | 0.1026 | air | conic |
| 9 | 13.3921 | 0.2316 | 1.67 / 20.4 | element 5, conic |
| 10 | 9.0399 | 0.1756 | air | conic |
| 11 | 22.508 | 0.25 | 1.67 / 20.4 | element 6, conic |
| 12 | 11.888 | 0.2219 | air | conic |
| 13 | 9.7507 | 0.3648 | 1.55 / 56.1 | element 7, conic |
| 14 | -2.0485 | 0.3749 | air | conic |
| 15 | -3.3846 | 0.3269 | 1.54 / 55.7 | element 8, conic |
| 16 | 1.7505 | 0.2506 | air | conic |
| 17 | infinity | 0.11 | 1.52 / 64.2 |  |
| 18 | infinity | 0.5034 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.1288 |
| 2 | 0.083 |
| 3 | -99 |
| 4 | -23.3995 |
| 5 | -19.9548 |
| 6 | 0.8729 |
| 7 | 70.067 |
| 8 | 65.638 |
| 9 | 9.4624 |
| 10 | 6.5359 |
| 11 | 60.0963 |
| 12 | -99 |
| 13 | 32.3567 |
| 14 | -21.295 |
| 15 | -1.1194 |
| 16 | -10.9739 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
