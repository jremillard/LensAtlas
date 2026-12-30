# Camera lens, 7 elements, 3.325 mm

- lens: US12674963B2/table-3
- source: US12674963B2
- example: Table 3, in text.md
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
| 1 | 16.597 | 0.821 | 1.773 / 49.62 | element 1 |
| 2 | 3.692 | 2.973 | air |  |
| 3 | -3.638 | 1.86 | 1.517 / 64.17 | element 2 |
| 4 | -7.402 | 0.2 | air |  |
| 5 | 8.611 | 3.996 | 1.804 / 46.5 | element 3 |
| 6 | -8.611 | 0.1 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 5.822 | 2 | 1.5365 / 55.91 | element 4, asphere |
| 9 | -3.793 | 0.08 | air | asphere |
| 10 | -6.603 | 0.522 | 1.6397 / 23.53 | element 5, asphere |
| 11 | 3.205 | 0.481 | air | asphere |
| 12 | 13.195 | 1.38 | 1.5365 / 55.91 | element 6, asphere |
| 13 | -5.208 | 0.692 | air | asphere |
| 14 | 12.366 | 0.684 | 1.5365 / 55.91 | element 7, asphere |
| 15 | 10.894 | 0.384 | air | asphere |
| 16 | infinity | 0.4 | 1.517 / 64.17 |  |
| 17 | infinity | 1.8 | air |  |
| 18 | infinity | 0.4 | 1.517 / 64.17 |  |
| 19 | infinity | 0.116 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.061743 | -2.4007E-03 | -2.9765E-04 | -2.439E-05 | -1.9528E-05 |
| 9 | -9.8752 | 1.1954E-02 | -7.3793E-03 | 1.1236E-03 | -7.0377E-05 |
| 10 | -33.385 | -1.2211E-02 | -2.6904E-04 | 5.8774E-04 | -6.086E-05 |
| 11 | 0.55242 | -1.8889E-02 | -2.9707E-03 | 1.5675E-03 | -1.9462E-04 |
| 12 | 23.57 | 3.2261E-02 | -1.2069E-02 | 2.2846E-03 | -1.6979E-04 |
| 13 | 2.7339 | 2.2043E-02 | -3.3001E-03 | 5.663E-04 | -2.6083E-05 |
| 14 | 13.661 | -9.6564E-03 | -2.4299E-03 | 5.9171E-04 | -5.3941E-05 |
| 15 | 13.526 | -1.4778E-02 | 1.214E-04 | 1.2956E-04 | -1.9478E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.325 | mm | 0.0133 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
