# Camera lens, 6 elements, 4.65 mm

- lens: US11635588B2/table-5
- source: US11635588B2
- example: Table 5, in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens assembly".
It has 6 elements with 12 aspheric surfaces. The focal length is 4.65 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5842 | air | 0 in the patent, stop |
| 2 | 1.6003 | 0.8244 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 5.1734 | 0.126 | air | 2 in the patent, asphere |
| 4 | 21.6322 | 0.25 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 6.0057 | 0.2268 | air | 4 in the patent, asphere |
| 6 | 8.8343 | 0.2864 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 8.5941 | 0.1873 | air | 6 in the patent, asphere |
| 8 | 20.2799 | 0.2929 | 1.65 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | 500 | 0.5567 | air | 8 in the patent, asphere |
| 10 | 21.9294 | 0.6832 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 41.4545 | 0.123 | air | 10 in the patent, asphere |
| 12 | 3.4267 | 0.6888 | 1.64 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.8221 | 0.4263 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.421 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0027 | -1.1719E-03 | 1.1665E-02 | -3.6435E-02 | 6.8719E-02 | -7.3038E-02 | 4.0152E-02 | -8.1965E-03 |
| 3 | 0 | -3.5348E-02 | 8.2635E-03 | -7.4041E-02 | 2.5126E-01 | -4.9108E-01 | 5.865E-01 | -4.2283E-01 |
| 4 | 99 | -5.2828E-02 | 7.5454E-02 | -2.3794E-01 | 8.4626E-01 | -1.7519E+00 | 2.2052E+00 | -1.6653E+00 |
| 5 | 5.5504 | -1.2961E-02 | 4.6725E-02 | 9.7096E-02 | -6.0115E-01 | 2.0126E+00 | -3.8036E+00 | 4.1709E+00 |
| 6 | -1.3607 | -4.2843E-02 | -8.0115E-02 | 3.9833E-01 | -1.683E+00 | 4.146E+00 | -6.4022E+00 | 6.0384E+00 |
| 7 | -45.9001 | -3.7852E-02 | -1.007E-01 | 4.5628E-01 | -1.3805E+00 | 2.4612E+00 | -2.8026E+00 | 1.9726E+00 |
| 8 | 99 | -9.0837E-02 | -1.0491E-01 | 3.3548E-01 | -5.0114E-01 | 3.6536E-01 | -1.3858E-02 | -2.042E-01 |
| 9 | 99 | -6.5753E-02 | -1.0927E-01 | 2.5063E-01 | -2.8639E-01 | 2.0554E-01 | -7.9554E-02 | 1.0681E-02 |
| 10 | 45.752 | 5.71E-02 | -1.3119E-01 | 7.888E-02 | -1.3363E-02 | -2.4156E-02 | 2.3149E-02 | -9.3448E-03 |
| 11 | 99 | 1.0596E-01 | -1.4137E-01 | 9.2608E-02 | -4.2747E-02 | 1.3658E-02 | -2.8841E-03 | 3.7993E-04 |
| 12 | -0.66 | -1.1883E-01 | 1.0795E-02 | 6.8045E-03 | -2.9002E-03 | 6.2685E-04 | -8.6768E-05 | 7.5497E-06 |
| 13 | -0.9817 | -1.844E-01 | 9.1226E-02 | -4.2533E-02 | 1.3972E-02 | -2.9862E-03 | 4.0436E-04 | -3.3369E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.4001E-03 | 4.3007E-04 |
| 3 | 1.682E-01 | -2.8296E-02 |
| 4 | 6.9527E-01 | -1.229E-01 |
| 5 | -2.477E+00 | 6.2695E-01 |
| 6 | -3.1834E+00 | 7.2269E-01 |
| 7 | -7.7903E-01 | 1.3344E-01 |
| 8 | 1.5076E-01 | -3.6033E-02 |
| 9 | 1.8548E-03 | -5.2506E-04 |
| 10 | 1.8354E-03 | -1.4228E-04 |
| 11 | -2.8167E-05 | 8.9675E-07 |
| 12 | -3.7043E-07 | 7.7448E-09 |
| 13 | 1.5307E-06 | -2.9943E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
