# Camera lens, 4 elements, 2.01 mm

- lens: US7474480B2/embodiment-2
- source: US7474480B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.01
- f_number: not given
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Subminiature imaging optical
system". It has 4 elements and 3 aspheric surfaces. The focal length is 2.01 mm, with a half field
of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.041 | 0.1284 | 1.5901 / 35.2 | element 1, asphere |
| 2 | infinity | 0.5 | 1.474 / 65.4 |  |
| 3 | infinity | 0.13 | 1.4431 / 49 | element 2 |
| 4 | 1.2688 | 0.347 | air |  |
| 5 | 1.9059 | 0.13 | 1.5148 / 47.8 | element 3, asphere |
| 6 | infinity | 0.5 | 1.474 / 65.4 |  |
| 7 | infinity | 0.1364 | 1.5901 / 35.2 | element 4 |
| 8 | -12.3649 | 0.7 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -2.994E-02 | 6.405E-03 | 4E+00 |
| 5 | 0 | -2.1431E-01 | 2.81122E-01 | -7.8924E-01 |
| 8 | 0 | -1.32772E-01 | -1.1354E-01 | -7.192E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.01 | mm | 0.00804 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
