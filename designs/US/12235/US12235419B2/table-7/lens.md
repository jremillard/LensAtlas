# Camera lens, 8 elements, 1.56 mm

- lens: US12235419B2/table-7
- source: US12235419B2
- example: Table 7, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.56
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens group". It has
8 elements with spherical surfaces only. The focal length is 1.56 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3151 behind surface 6, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.7962 | 0.2749 | 1.55 / 56.1 | element 1, conic |
| 2 | 1.4941 | 0.5298 | air | conic |
| 3 | 3.6093 | 0.4216 | 1.57 / 38 | element 2, conic |
| 4 | 6.3218 | 0.4689 | air | conic |
| 5 | 2.5221 | 1 | 1.67 / 20.4 | element 3, conic |
| 6 | 3.68 | 0.3432 | air | conic |
| 7 | 5.4248 | 0.3598 | 1.55 / 56.1 | element 4, conic |
| 8 | -13.4701 | 0.0685 | air | conic |
| 9 | 4.3714 | 0.8247 | 1.55 / 56.1 | element 5, conic |
| 10 | -2.0864 | 0.1358 | air | conic |
| 11 | -3.0429 | 0.4157 | 1.67 / 20.4 | element 6, conic |
| 12 | -100 | 0.3498 | air |  |
| 13 | 1.9906 | 1.1889 | 1.55 / 56.1 | element 7, conic |
| 14 | -1.4412 | 0.1414 | air | conic |
| 15 | -3.5985 | 0.4045 | 1.67 / 20.4 | element 8, conic |
| 16 | 2.2715 | 0.4247 | air | conic |
| 17 | infinity | 0.21 | 1.52 / 64.2 |  |
| 18 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | 1.9847 |
| 2 | -1.3366 |
| 3 | -0.3567 |
| 4 | 13.0762 |
| 5 | -1.078 |
| 6 | 0.0281 |
| 7 | 26.2073 |
| 8 | -99 |
| 9 | 7.0916 |
| 10 | -0.822 |
| 11 | 5.3684 |
| 13 | -0.907 |
| 14 | -0.9694 |
| 15 | -0.771 |
| 16 | -99 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.56 | mm | 0.00624 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.54692). The
  patent means something else, or the number was misread.
