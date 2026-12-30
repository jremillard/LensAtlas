# Camera lens, 5 elements, 2.57 mm

- lens: US10451843B2/example-1
- source: US10451843B2
- example: Example 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.57
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and electronic
device including the same". It has 5 elements with spherical surfaces only. The focal length is 2.57
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1615 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.436 | 1.5448 / 56.05 | element 1 |
| 2 | 5.188 | 0.323 | air |  |
| 3 | infinity | -0.13 | air | stop |
| 4 | 1.176 | 0.57 | 1.5448 / 56.05 | element 2, conic |
| 5 | -3.29 | 0.025 | air | conic |
| 6 | 3.954 | 0.2 | 1.63972 / 23.52 | element 3 |
| 7 | 1.462 | 0.54 | air |  |
| 8 | -2.019 | 0.558 | 1.5448 / 56.05 | element 4 |
| 9 | -0.571 | 0.025 | air | conic |
| 10 | 4.521 | 0.34 | 1.5448 / 56.05 | element 5, conic |
| 11 | 0.58 | 0.279 | air | conic |
| 12 | infinity | 0.32 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.5309 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 4 | -0.882221107 |
| 5 | -3.121251873 |
| 9 | -6.18082836 |
| 10 | 3.135656941 |
| 11 | -5.926118676 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.57 | mm | 0.0103 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
