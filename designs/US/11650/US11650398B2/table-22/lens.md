# Miniature camera lens, 6 elements, 6.7 mm

- lens: US11650398B2/table-22
- source: US11650398B2
- example: Table 22, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.7
- half_field_deg: 28.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Camera lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 6.7 mm, with a half field of 28.1
degrees.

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
- Half field: 28.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8534 | 0.3428 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.9578 | 0.12 | air | asphere |
| 3 | 2.4469 | 0.8268 | 1.55 / 56.1 | element 2, asphere |
| 4 | -1301.3061 | 0.0799 | air | asphere |
| 5 | 12.3054 | 0.342 | 1.67 / 20.4 | element 3, asphere |
| 6 | 3.2463 | 0.2916 | air | asphere |
| 7 | infinity | 0.4089 | air |  |
| 8 | 13.5935 | 0.2375 | 1.55 / 56.1 | element 4, asphere |
| 9 | 12.5521 | 0.987 | air | asphere |
| 10 | -10.2901 | 0.5303 | 1.67 / 20.4 | element 5, asphere |
| 11 | -4.7805 | 0.5042 | air | asphere |
| 12 | 11.0078 | 0.3 | 1.55 / 56.1 | element 6, asphere |
| 13 | 2.3131 | 1.0153 | air | asphere |
| 14 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3137 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.7163E-03 | -1.7572E-02 | 2.3512E-02 | -1.5363E-02 | 4.1748E-03 | 7.6063E-04 | -7.3937E-04 | 1.4342E-04 | -7.8342E-06 |
| 2 | 0 | 1.7385E-03 | -8.0027E-02 | 1.9387E-01 | -2.5435E-01 | 2.1644E-01 | -1.2224E-01 | 4.4683E-02 | -9.5843E-03 | 9.0488E-04 |
| 3 | -0.0001 | 1.0951E-02 | -6.2759E-02 | 1.6523E-01 | -2.3384E-01 | 2.1174E-01 | -1.2777E-01 | 4.9622E-02 | -1.1065E-02 | 1.0418E-03 |
| 4 | -99 | -3.4647E-02 | 4.4348E-02 | -3.0386E-03 | -6.4314E-02 | 6.9944E-02 | -2.5875E-02 | -1.0254E-03 | 2.7511E-03 | -4.6811E-04 |
| 5 | 33.4728 | -3.4289E-02 | 5.0703E-02 | 8.9246E-02 | -2.9702E-01 | 3.5935E-01 | -2.2221E-01 | 6.9496E-02 | -8.7127E-03 | 0 |
| 6 | 3.4151 | -2.2395E-02 | 9.0826E-02 | -2.8225E-01 | 1.0085E+00 | -2.2454E+00 | 2.9891E+00 | -2.3147E+00 | 9.6342E-01 | -1.6684E-01 |
| 8 | 85.2317 | -9.8412E-02 | 8.7295E-02 | -2.4127E-01 | 8.4262E-01 | -1.7408E+00 | 2.2358E+00 | -1.7262E+00 | 7.3145E-01 | -1.3072E-01 |
| 9 | 97.6217 | -9.8101E-02 | 6.8601E-02 | -1.1026E-01 | 2.6646E-01 | -3.9246E-01 | 3.739E-01 | -2.1634E-01 | 6.8065E-02 | -8.8982E-03 |
| 10 | 43.0769 | -1.7158E-02 | -6.6558E-02 | 7.1809E-02 | -7.0595E-02 | 4.9518E-02 | -2.5188E-02 | 7.9543E-03 | -1.3041E-03 | 8.3237E-05 |
| 11 | 0 | 3.5358E-03 | -6.7382E-02 | 6.7102E-02 | -4.9816E-02 | 2.5319E-02 | -8.9128E-03 | 1.9699E-03 | -2.3611E-04 | 1.1545E-05 |
| 12 | 24.3616 | -2.1765E-01 | 9.465E-02 | -2.153E-02 | 1.4397E-03 | -8.6483E-05 | 1.1804E-04 | -2.7413E-05 | 2.359E-06 | -7.1421E-08 |
| 13 | -13.9096 | -1.3283E-01 | 6.4626E-02 | -2.0378E-02 | 4.0344E-03 | -5.107E-04 | 3.8524E-05 | -1.5614E-06 | 2.7062E-08 | -5.5533E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.7 | mm | 0.102 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 6.706 mm and the rays meet; with the printed ones it is
  6.607 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
