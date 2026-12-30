# Camera lens, 8 elements, 3.95 mm

- lens: US11493733B2/example-12
- source: US11493733B2
- example: Example 12, in text.md
- type: camera lens
- elements: 8
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.95
- f_number: not given
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens assembly".
It has 8 elements with spherical surfaces only. The focal length is 3.95 mm, with a half field of 37
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0595 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8255 | 0.6708 | 1.55 / 56.1 | element 1, conic |
| 2 | 10.8819 | 0.119 | air | conic |
| 3 | 7.1848 | 0.23 | 1.67 / 20.4 | element 2, conic |
| 4 | 6.2945 | 0.04 | air | conic |
| 5 | 5.5664 | 0.23 | 1.67 / 20.4 | element 3, conic |
| 6 | 3.1164 | 0.2039 | air | conic |
| 7 | 8.7232 | 0.4317 | 1.55 / 56.1 | element 4, conic |
| 8 | -9.9208 | 0.1367 | air | conic |
| 9 | -1245.08 | 0.2527 | 1.67 / 20.4 | element 5, conic |
| 10 | 9.4497 | 0.1471 | air | conic |
| 11 | -41.4692 | 0.3003 | 1.67 / 20.4 | element 6, conic |
| 12 | -39.3965 | 0.1314 | air | conic |
| 13 | 11.0956 | 0.502 | 1.55 / 56.1 | element 7, conic |
| 14 | -1.8839 | 0.3301 | air | conic |
| 15 | -3.4589 | 0.2965 | 1.54 / 55.7 | element 8, conic |
| 16 | 1.5919 | 0.2375 | air | conic |
| 17 | infinity | 0.11 | 1.52 / 64.2 |  |
| 18 | infinity | 0.4903 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.0956 |
| 2 | 0.04 |
| 3 | -7.9735 |
| 4 | -0.6578 |
| 5 | -11.7402 |
| 6 | -3.2645 |
| 7 | 67.6218 |
| 8 | 58.9919 |
| 9 | -99 |
| 10 | 40.1345 |
| 11 | -99 |
| 12 | 1.2087 |
| 13 | 33.1875 |
| 14 | -9.8945 |
| 15 | -1.0356 |
| 16 | -12.57 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.95 | mm | 0.0158 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
