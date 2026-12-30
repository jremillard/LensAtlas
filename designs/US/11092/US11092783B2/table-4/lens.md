# Camera lens, 7 elements, f/1.89

- lens: US11092783B2/table-4
- source: US11092783B2
- example: Table 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: 1.89
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system". It has 7
elements with spherical surfaces only. The patent prints no focal length; the table gives 1.182 mm at f/1.89.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 0.6254.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7656 | 0.2 | 1.55 / 56.1 | element 1, conic |
| 2 | 0.5682 | 0.8039 | air | conic |
| 3 | -8.7139 | 0.566 | 1.67 / 20.3 | element 2 |
| 4 | -10.7565 | 0.03 | air |  |
| 5 | 1.816 | 0.3443 | 1.67 / 20.3 | element 3, conic |
| 6 | 1.346 | 0.03 | air | conic |
| 7 | 0.8823 | 0.4475 | 1.55 / 56.1 | element 4, conic |
| 8 | -1.4367 | 0.2246 | air | conic |
| 9 | 2.1458 | 0.2 | 1.67 / 20.3 | element 5, conic |
| 10 | 1.1898 | 0.0647 | air | conic |
| 11 | 1.48 | 0.2 | 1.55 / 56.1 | element 6, conic |
| 12 | 1.4 | 0.3042 | air | conic |
| 13 | 1.2682 | 0.3771 | 1.55 / 56.1 | element 7, conic |
| 14 | 1.9312 | 0.3714 | air | conic |
| 15 | infinity | 0.21 | 1.52 / 64.2 |  |
| 16 | infinity | 0.3263 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -3.8441 |
| 2 | -1.8848 |
| 5 | -11 |
| 6 | -5.7527 |
| 7 | -3.1605 |
| 8 | -0.6756 |
| 9 | -10.7958 |
| 10 | -7.0761 |
| 11 | -6.7594 |
| 12 | -11 |
| 13 | -8.1232 |
| 14 | -2.3158 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.3263 | mm | 0.024 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 1.182 mm follows from the table. The entrance pupil is this divided by the printed
  F-number, 1.89.
