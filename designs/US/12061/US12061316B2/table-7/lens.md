# Camera lens, 6 elements, 2.8 mm

- lens: US12061316B2/table-7
- source: US12061316B2
- example: Table 7, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8
- f_number: 2.4518
- half_field_deg: 60.28
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 6 elements and one aspheric surface. The focal length is 2.8 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4982 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.219 | 0.3023 | 1.5459 / 56.11 | element 1, asphere |
| 2 | 10.2529 | 0.9964 | air |  |
| 3 | 4.7876 | 0.923 | 1.5459 / 56.11 | element 2 |
| 4 | -1.6517 | 0.025 | air |  |
| 5 | 3.6562 | 0.2354 | 1.6795 / 19.25 | element 3 |
| 6 | 2.009 | 0.6604 | air |  |
| 7 | -10.9207 | 0.9368 | 1.5459 / 56.11 | element 4 |
| 8 | -1.1876 | 0.025 | air |  |
| 9 | -14.3579 | 0.37 | 1.6461 / 23.53 | element 5 |
| 10 | -8.9541 | 0.1651 | air |  |
| 11 | -28.239 | 0.37 | 1.5459 / 56.11 | element 6 |
| 12 | 1.1334 | 0.3582 | air |  |
| 13 | infinity | 0.11 | 1.5183 / 64.17 |  |
| 14 | infinity | 0.6303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A5 | A7 | A9 | A11 | A13 | A15 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.197 | -1.38E-01 | 1.25E-01 | -9E-02 | 2E+00 | 4.6E-02 | -1E-02 | 3E+00 |

| surface | A17 |
|---|---|
| 1 | 1E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.051 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the aspheric terms with three decimals. That is too coarse for the high ones:
  real rays far from the axis do not meet in a point. The first-order values are not affected.
