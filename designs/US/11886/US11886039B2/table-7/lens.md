# Miniature camera lens, 6 elements, 3.5 mm

- lens: US11886039B2/table-7
- source: US11886039B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
group". It has 6 elements and 12 aspheric surfaces. The focal length is 3.5 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2908 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3164 | 0.4964 | 1.55 / 56.1 | element 1, asphere |
| 2 | 4.7619 | 0.0495 | air | asphere |
| 3 | 5.2632 | 0.21 | 1.68 / 19.2 | element 2, asphere |
| 4 | 2.8538 | 0.2341 | air | asphere |
| 5 | 33.3333 | 0.2837 | 1.55 / 56.1 | element 3, asphere |
| 6 | 21.5583 | 0.105 | air | asphere |
| 7 | 7.1429 | 0.21 | 1.68 / 19.2 | element 4, asphere |
| 8 | 6.9445 | 0.3838 | air | asphere |
| 9 | 5.7348 | 0.4017 | 1.55 / 56.1 | element 5, asphere |
| 10 | -3.2364 | 0.6587 | air | asphere |
| 11 | -3.8822 | 0.315 | 1.55 / 56.1 | element 6, asphere |
| 12 | 2.0222 | 0.3548 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.1871 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.4716 | 1.1595E-02 | 2.2831E-01 | -1.9058E+00 | 1.0141E+01 | -3.4164E+01 | 7.2693E+01 | -9.4651E+01 | 6.8552E+01 | -2.1149E+01 |
| 2 | 1.6216 | -1.9562E-01 | 1.6084E-01 | 1.074E+00 | -4.6725E+00 | 6.3674E+00 | 6.4746E+00 | -3.4127E+01 | 4.3716E+01 | -1.9694E+01 |
| 3 | 0 | -2.2665E-01 | 2.9939E-01 | 1.8694E+00 | -1.0512E+01 | 2.7749E+01 | -4.0267E+01 | 2.6752E+01 | 1.3531E+00 | -7.9088E+00 |
| 4 | -7.1758 | -5.51E-02 | 7.302E-01 | -5.5527E+00 | 4.1088E+01 | -1.8941E+02 | 5.3108E+02 | -8.8533E+02 | 8.0743E+02 | -3.0909E+02 |
| 5 | -62.925 | -1.598E-01 | 8.5432E-01 | -8.6785E+00 | 5.2193E+01 | -2.0278E+02 | 4.9489E+02 | -7.3063E+02 | 5.9059E+02 | -1.974E+02 |
| 6 | 86.7202 | -4.1549E-01 | 1.7087E+00 | -7.2992E+00 | 2.1328E+01 | -4.3109E+01 | 5.4524E+01 | -3.8483E+01 | 1.1188E+01 | 6.157E-01 |
| 7 | 0 | -7.6234E-01 | 2.1937E+00 | -7.6379E+00 | 2.3545E+01 | -5.5335E+01 | 8.8403E+01 | -8.8716E+01 | 5.0733E+01 | -1.2777E+01 |
| 8 | 0 | -6.0567E-01 | 1.37E+00 | -4.1268E+00 | 1.0992E+01 | -2.1071E+01 | 2.658E+01 | -2.0216E+01 | 8.2947E+00 | -1.4051E+00 |
| 9 | 12.6087 | -7.354E-02 | -3.2681E-01 | 1.1089E+00 | -2.1328E+00 | 2.4009E+00 | -1.6902E+00 | 7.3077E-01 | -1.7485E-01 | 1.753E-02 |
| 10 | -15.7575 | 1.7656E-02 | -2.6645E-01 | 7.3593E-01 | -1.0405E+00 | 8.4053E-01 | -4.0871E-01 | 1.1908E-01 | -1.925E-02 | 1.332E-03 |
| 11 | -1.2121 | -4.448E-01 | 4.2902E-01 | -2.0756E-01 | 6.2284E-02 | -1.202E-02 | 1.466E-03 | -1E-04 | 3.66E-06 | -3.2E-08 |
| 12 | -18.5164 | -2.4119E-01 | 2.1072E-01 | -1.2235E-01 | 4.7187E-02 | -1.191E-02 | 1.88E-03 | -1.7E-04 | 8.13E-06 | -1.4E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.0572 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.678 for 1.68 / 19.2 the focal length is 3.499 mm and the rays meet; with the printed ones it is
  3.45 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
