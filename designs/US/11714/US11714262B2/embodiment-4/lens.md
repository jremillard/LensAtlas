# Camera lens, 5 elements, 3.294 mm

- lens: US11714262B2/embodiment-4
- source: US11714262B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.294
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has 5
elements and 3 aspheric surfaces. The focal length is 3.294 mm.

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
| 1 | 2.136 | 1.453 | 1.5444 / 55.82 | element 1 |
| 2 | 19.709 | 0.145 | air | asphere |
| 3 | 1.951 | 0.2 | 1.67 / 19.39 | element 2, asphere |
| 4 | 1.853 | 0.277 | air |  |
| 5 | -2.18 | 0.2 | 1.67 / 19.39 | element 3, asphere |
| 6 | -3.115 | 0.03 | air |  |
| 7 | 3.482 | 0.488 | 1.5444 / 55.82 | element 4 |
| 8 | -1.952 | 0.379 | air |  |
| 9 | 4.324 | 0.315 | 1.5346 / 55.69 | element 5 |
| 10 | 0.858 | 0.364 | air |  |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.338 | air | to the image |

Materials are index / Abbe number.

| surface | K | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|
| 2 | 0.235 | 7.65E-01 | 0 | 0 | 0 |
| 3 | 0.185 | 9.65E-01 | 2.025E+00 | 0 | 0 |
| 5 | 0.375 | 6.25E-01 | 8.25E-01 | 8.85E-01 | 1.215E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.294 | mm | 0.0132 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
