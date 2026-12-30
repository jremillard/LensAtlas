# Camera lens, 7 elements, 3.325 mm

- lens: US12674963B2/table-1
- source: US12674963B2
- example: Table 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.325
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 7
elements and 8 aspheric surfaces. The focal length is 3.325 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 behind surface 6, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.572 | 0.805 | 1.773 / 49.62 | element 1 |
| 2 | 3.657 | 2.965 | air |  |
| 3 | -3.738 | 1.846 | 1.517 / 64.17 | element 2 |
| 4 | -7.191 | 0.2 | air |  |
| 5 | 8.541 | 4.093 | 1.804 / 46.5 | element 3 |
| 6 | -8.541 | 0.1 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 5.711 | 2 | 1.5365 / 55.91 | element 4, asphere |
| 9 | -4.637 | 0.08 | air | asphere |
| 10 | -6.404 | 0.519 | 1.6397 / 23.53 | element 5, asphere |
| 11 | 3.315 | 0.431 | air | asphere |
| 12 | 7.402 | 1.618 | 1.5365 / 55.91 | element 6, asphere |
| 13 | -5.067 | 0.543 | air | asphere |
| 14 | 11.466 | 0.6 | 1.5365 / 55.91 | element 7, asphere |
| 15 | 7.272 | 0.39 | air | asphere |
| 16 | infinity | 0.4 | 1.517 / 64.17 |  |
| 17 | infinity | 1.8 | air |  |
| 18 | infinity | 0.4 | 1.517 / 64.17 |  |
| 19 | infinity | 0.11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.070642 | -2.4369E-03 | -4.6737E-04 | -1.1169E-05 | -2.0495E-05 |
| 9 | -7.515 | 1.1083E-02 | -7.2883E-03 | 1.1135E-03 | -6.7702E-05 |
| 10 | -20.4 | -1.4445E-02 | 2.2319E-03 | -5.912E-05 | -5.2918E-06 |
| 11 | 0.83447 | -2.2231E-02 | -3.4868E-04 | 1.026E-03 | -1.7444E-04 |
| 12 | 2.652 | 2.0724E-02 | -8.9739E-03 | 1.8565E-03 | -1.4093E-04 |
| 13 | 2.7857 | 1.6853E-02 | -1.25E-03 | -4.0621E-05 | 4.9122E-05 |
| 14 | 18.21 | -2.6214E-02 | 1.0575E-03 | -2.805E-04 | 3.786E-05 |
| 15 | -26.076 | -2.0768E-02 | 1.7587E-03 | -1.6205E-04 | 9.8983E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.325 | mm | 0.0133 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
