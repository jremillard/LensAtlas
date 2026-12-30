# Camera lens, 5 elements, 3.304 mm

- lens: US11714262B2/embodiment-2
- source: US11714262B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.304
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has 5
elements and 2 aspheric surfaces. The focal length is 3.304 mm.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.947 | 1.227 | 1.5444 / 55.82 | element 1 |
| 2 | -7.696 | 0.05 | air | asphere |
| 3 | -11.629 | 0.22 | 1.67 / 19.39 | element 2, asphere |
| 4 | 13.942 | 0.205 | air |  |
| 5 | -128.493 | 0.24 | 1.64 / 23.54 | element 3 |
| 6 | 5.576 | 0.275 | air |  |
| 7 | 2.855 | 0.636 | 1.5444 / 55.82 | element 4 |
| 8 | -2.852 | 0.136 | air |  |
| 9 | 1.117 | 0.333 | 1.5346 / 55.69 | element 5 |
| 10 | 0.558 | 0.283 | air |  |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.555 | air | to the image |

Materials are index / Abbe number.

| surface | K | A14 | A16 |
|---|---|---|---|
| 2 | 0.645 | 7.75E-01 | 0 |
| 3 | 0.255 | 1.065E+00 | 2.025E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.304 | mm | 0.0132 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
