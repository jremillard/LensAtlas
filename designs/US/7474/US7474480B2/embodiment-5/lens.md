# Miniature camera lens, 4 elements, 2.06 mm

- lens: US7474480B2/embodiment-5
- source: US7474480B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.06
- f_number: not given
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Subminiature imaging
optical system". It has 4 elements and 4 aspheric surfaces. The focal length is 2.06 mm, with a half
field of 30 degrees.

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
| 1 | 2.3486 | 0.1344 | 1.5901 / 35.2 | element 1, asphere |
| 2 | infinity | 0.5 | 1.474 / 65.4 |  |
| 3 | infinity | 0.1226 | 1.5901 / 35.2 | element 2 |
| 4 | -5.0676 | 0.799 | air | asphere |
| 5 | 2.1051 | 0.13 | 1.5901 / 35.2 | element 3, asphere |
| 6 | infinity | 0.5 | 1.474 / 65.4 |  |
| 7 | infinity | 0.12 | 1.4431 / 49 | element 4 |
| 8 | 4.2187 | 0.7 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -8.749E-02 | -4.326E-02 | 0 |
| 4 | 0 | -3.189E-02 | -5.0788E-01 | -3.2828E-01 |
| 5 | 0 | -4.0412E-01 | 1.00041E+00 | -1.40748E+00 |
| 8 | 0 | -2.4978E-01 | 4.79152E-01 | -3.7304E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.06 | mm | 0.00824 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
