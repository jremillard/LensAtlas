# Camera lens, 7 elements, 2.733 mm

- lens: US12607830B2/embodiment-3
- source: US12607830B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.733
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 7
elements and 2 aspheric surfaces. The focal length is 2.733 mm.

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
| 1 | 2.694 | 0.796 | 1.7 / 48.11 | element 1 |
| 2 | 1.225 | 1.006 | air | asphere |
| 3 | -74.076 | 0.244 | 1.661 / 20.53 | element 2, asphere |
| 4 | -7.716 | 0.281 | air |  |
| 5 | 3.084 | 0.344 | 1.537 / 55.98 | element 3 |
| 6 | 177.131 | 0.186 | air |  |
| 7 | 5.046 | 0.149 | 1.661 / 20.53 | element 4 |
| 8 | 2.479 | 0.03 | air |  |
| 9 | 3.588 | 0.547 | 1.5891 / 61.25 | element 5 |
| 10 | -2.145 | 1.09 | air |  |
| 11 | 4.202 | 0.277 | 1.661 / 20.53 | element 6 |
| 12 | 2.114 | 0.387 | air |  |
| 13 | 2.74 | 0.973 | 1.537 / 55.98 | element 7 |
| 14 | 2.494 | 0.28 | air |  |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.203 | air | to the image |

Materials are index / Abbe number.

| surface | K | A14 | A16 |
|---|---|---|---|
| 2 | 0.175 | 1.115E+00 | 0 |
| 3 | 0.285 | 7.05E-01 | 8.35E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.733 | mm | 0.0109 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
