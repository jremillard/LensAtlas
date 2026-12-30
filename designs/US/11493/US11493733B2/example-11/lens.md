# Camera lens, 8 elements, 4 mm

- lens: US11493733B2/example-11
- source: US11493733B2
- example: Example 11, in text.md
- type: camera lens
- elements: 8
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: not given
- half_field_deg: 35.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens assembly".
It has 8 elements with spherical surfaces only. The focal length is 4 mm, with a half field of 35.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0601 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 35.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8234 | 0.6684 | 1.55 / 56.1 | element 1, conic |
| 2 | 10.3269 | 0.1202 | air | conic |
| 3 | 7.3621 | 0.23 | 1.67 / 20.4 | element 2, conic |
| 4 | 5.6968 | 0.04 | air | conic |
| 5 | 5.0067 | 0.23 | 1.67 / 20.4 | element 3, conic |
| 6 | 3.1652 | 0.2011 | air | conic |
| 7 | 8.6783 | 0.4254 | 1.55 / 56.1 | element 4, conic |
| 8 | -10.3601 | 0.1354 | air | conic |
| 9 | 289.9099 | 0.2492 | 1.67 / 20.4 | element 5, conic |
| 10 | 9.1444 | 0.1476 | air | conic |
| 11 | -35.0143 | 0.3073 | 1.67 / 20.4 | element 6, conic |
| 12 | -33.9758 | 0.1309 | air | conic |
| 13 | 10.8803 | 0.4824 | 1.55 / 56.1 | element 7, conic |
| 14 | -1.8716 | 0.3236 | air | conic |
| 15 | -3.4909 | 0.2907 | 1.54 / 55.7 | element 8, conic |
| 16 | 1.5974 | 0.2575 | air | conic |
| 17 | infinity | 0.11 | 1.52 / 64.2 |  |
| 18 | infinity | 0.5103 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.097 |
| 2 | 0.04 |
| 3 | -6.9715 |
| 4 | -1.5945 |
| 5 | -10.5676 |
| 6 | -3.4234 |
| 7 | 67.7174 |
| 8 | 57.1242 |
| 9 | -99 |
| 10 | 39.4012 |
| 11 | 76.2637 |
| 12 | 98.5017 |
| 13 | 34.0865 |
| 14 | -10.1296 |
| 15 | -1.0522 |
| 16 | -12.9506 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
