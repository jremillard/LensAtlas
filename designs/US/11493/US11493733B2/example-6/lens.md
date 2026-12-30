# Camera lens, 8 elements, 3.9 mm

- lens: US11493733B2/example-6
- source: US11493733B2
- example: Example 6, in text.md
- type: camera lens
- elements: 8
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: not given
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens assembly".
It has 8 elements with spherical surfaces only. The focal length is 3.9 mm, with a half field of
36.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.08735 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.815 | 0.665 | 1.55 / 56.1 | element 1, conic |
| 2 | 10.61 | 0.1747 | air | conic |
| 3 | -75.7663 | 0.235 | 1.67 / 20.4 | element 2, conic |
| 4 | -402.586 | 0.035 | air | conic |
| 5 | 12.9754 | 0.23 | 1.67 / 20.4 | element 3, conic |
| 6 | 4.1623 | 0.1946 | air | conic |
| 7 | 10.0556 | 0.395 | 1.55 / 56.1 | element 4, conic |
| 8 | -9.8622 | 0.1144 | air | conic |
| 9 | 12.3153 | 0.23 | 1.67 / 20.4 | element 5, conic |
| 10 | 7.8052 | 0.1627 | air | conic |
| 11 | 13.9287 | 0.2792 | 1.67 / 20.4 | element 6, conic |
| 12 | 11.0809 | 0.2173 | air | conic |
| 13 | 9.9433 | 0.3338 | 1.55 / 56.1 | element 7, conic |
| 14 | -2.0721 | 0.3779 | air | conic |
| 15 | -3.4417 | 0.3218 | 1.54 / 55.7 | element 8, conic |
| 16 | 1.7572 | 0.2504 | air | conic |
| 17 | infinity | 0.11 | 1.52 / 64.2 |  |
| 18 | infinity | 0.5032 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.1126 |
| 2 | 0.0888 |
| 3 | -96.1793 |
| 4 | -99 |
| 5 | -54.4846 |
| 6 | 0.2338 |
| 7 | 76.0496 |
| 8 | 64.2839 |
| 9 | 25.4207 |
| 10 | 6.125 |
| 11 | -8.1695 |
| 12 | -96.1153 |
| 13 | 32.3995 |
| 14 | -22.9247 |
| 15 | -1.1453 |
| 16 | -11.0079 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
