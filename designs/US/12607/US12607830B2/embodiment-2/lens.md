# Camera lens, 7 elements, 3.03 mm

- lens: US12607830B2/embodiment-2
- source: US12607830B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.03
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 7
elements and 2 aspheric surfaces. The focal length is 3.03 mm.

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
| 1 | 2.702 | 1 | 1.804 / 46.57 | element 1 |
| 2 | 1.319 | 0.929 | air | asphere |
| 3 | 584.551 | 0.268 | 1.661 / 20.53 | element 2, asphere |
| 4 | -9.262 | 0.238 | air |  |
| 5 | 3.094 | 0.273 | 1.537 / 55.98 | element 3 |
| 6 | 197.78 | 0.17 | air |  |
| 7 | 5.863 | 0.153 | 1.661 / 20.53 | element 4 |
| 8 | 2.687 | 0.12 | air |  |
| 9 | 3.761 | 0.763 | 1.5891 / 61.25 | element 5 |
| 10 | -2.19 | 1.131 | air |  |
| 11 | 5.2 | 0.309 | 1.661 / 20.53 | element 6 |
| 12 | 2.299 | 0.414 | air |  |
| 13 | 2.136 | 0.858 | 1.537 / 55.98 | element 7 |
| 14 | 1.867 | 0.314 | air |  |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A14 | A16 |
|---|---|---|---|
| 2 | 0.355 | 9.45E-01 | 0 |
| 3 | 0.295 | 7.45E-01 | 8.45E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.03 | mm | 0.0121 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
