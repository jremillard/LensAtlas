# Miniature camera lens, 7 elements, 3.772 mm

- lens: US10288849B1/embodiment-1
- source: US10288849B1
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.772
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
7 elements and 8 aspheric surfaces. The focal length is 3.772 mm.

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
| 1 | 1.5374 | 0.209 | 1.6713 / 19.24 | element 1, asphere |
| 2 | 1.2292 | 0.067 | air | asphere |
| 3 | 2.0883 | 0.484 | 1.5445 / 55.99 | element 2, asphere |
| 4 | -33.6773 | 0.03 | air | asphere |
| 5 | 2.8036 | 0.27 | 1.6713 / 19.24 | element 3, asphere |
| 6 | 2.4601 | 0.418 | air | asphere |
| 7 | 9.7548 | 0.437 | 1.6713 / 19.24 | element 4, asphere |
| 8 | 4.9046 | 0.244 | air | asphere |
| 9 | -7.7419 | 0.954 | 1.5449 / 55.93 | element 5 |
| 10 | -0.9942 | 0.006 | air |  |
| 11 | -330.5143 | 0.2 | 1.713 / 53.94 | element 6 |
| 12 | 17.236 | 0.216 | air |  |
| 13 | 22.3971 | 0.666 | 1.5352 / 56.09 | element 7 |
| 14 | 1.1642 | 0.515 | air |  |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A14 | A16 |
|---|---|---|---|
| 1 | 0 | -3.2762E+00 | -5.6763E-02 |
| 2 | 0 | -3.2179E+00 | -4.1089E-02 |
| 3 | 0 | -9.441E+00 | 1.3489E-01 |
| 4 | 0 | 1.0179E+02 | 7.0315E-02 |
| 5 | 0 | 0 | -3.5037E-02 |
| 6 | 0 | 0 | -9.3498E-02 |
| 7 | 0 | -9.4617E+01 | -1.2303E-01 |
| 8 | 0 | 6.5413E+00 | -9.4904E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.772 | mm | 0.0151 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
