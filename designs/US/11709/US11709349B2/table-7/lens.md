# Miniature camera lens, 6 elements, 5.99 mm

- lens: US11709349B2/table-7
- source: US11709349B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- half_field_deg: 24.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.99 mm, with a half
field of 24.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5581 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 24.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5791 | 0.861 | 1.55 / 56.1 | element 1, asphere |
| 2 | -8.8843 | 0.05 | air | asphere |
| 3 | -283.8950 | 0.2392 | 1.67 / 20.4 | element 2, asphere |
| 4 | 4.1435 | 0.4086 | air | asphere |
| 5 | 20.9973 | 0.2506 | 1.55 / 56.1 | element 3, asphere |
| 6 | 6.1315 | 0.4946 | air | asphere |
| 7 | -5.3482 | 0.5082 | 1.65 / 23.5 | element 4, asphere |
| 8 | -5.5663 | 0.0863 | air | asphere |
| 9 | -2.7484 | 0.2 | 1.55 / 56.1 | element 5, asphere |
| 10 | -5.8179 | 0.8946 | air | asphere |
| 11 | -3.6252 | 0.7934 | 1.55 / 56.1 | element 6, asphere |
| 12 | -17.5110 | 0.1853 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.3295 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0564 | -7.89E-03 | -9.39E-03 | 2.2714E-02 | -8.074E-02 | 1.5731E-01 | -1.854E-01 | 1.2786E-01 | -4.805E-02 | 7.688E-03 |
| 2 | 1.6167 | 4.085E-02 | -5.226E-02 | 2.2297E-01 | -5.5308E-01 | 7.5609E-01 | -6.2332E-01 | 3.2248E-01 | -1.0028E-01 | 1.4875E-02 |
| 3 | -99 | 4.0257E-02 | -1.86E-03 | 1.6968E-01 | -4.5423E-01 | 4.2654E-01 | -3.581E-02 | -2.0727E-01 | 1.3563E-01 | -2.693E-02 |
| 4 | 6.0361 | 1.7871E-02 | 1.2372E-01 | -3.9922E-01 | 1.6645E+00 | -4.6298E+00 | 7.5827E+00 | -7.1526E+00 | 3.5979E+00 | -7.5197E-01 |
| 5 | 99 | 8.0248E-02 | -2.408E-02 | 1.0651E+00 | -5.0884E+00 | 1.4299E+01 | -2.4911E+01 | 2.6657E+01 | -1.5982E+01 | 4.1252E+00 |
| 6 | 3.648 | 2.6427E-02 | -1.295E-02 | 4.3982E-01 | -1.5877E+00 | 2.8924E+00 | -2.4251E+00 | 2.0637E-02 | 1.5711E+00 | -8.1328E-01 |
| 7 | -16.0656 | -1.9911E-01 | -3.3891E-01 | 1.4257E+00 | -5.9431E+00 | 1.42E+01 | -2.1758E+01 | 1.9862E+01 | -9.9666E+00 | 2.234E+00 |
| 8 | 0.006 | -1.6327E-01 | -6.652E-02 | -3.3278E-01 | 1.1004E+00 | -4.0662E-01 | -2.1895E+00 | 3.5682E+00 | -2.2026E+00 | 5.0635E-01 |
| 9 | 3.5589 | 1.0836E-02 | -7.812E-02 | -6.1719E-01 | 3.0383E+00 | -5.0823E+00 | 4.0846E+00 | -1.4796E+00 | 7.7786E-02 | 5.8527E-02 |
| 10 | -34.4829 | 5.7407E-02 | -1.348E-01 | 4.1236E-01 | -6.0217E-01 | 5.0046E-01 | -2.5642E-01 | 8.0323E-02 | -1.41E-02 | 1.06E-03 |
| 11 | -6.0287 | -6.173E-02 | 3.5997E-02 | -2.408E-02 | 1.0972E-02 | -3.07E-03 | 8.42E-04 | -2.4E-04 | 3.98E-05 | -2.7E-06 |
| 12 | 67.311 | -9.869E-02 | 5.4252E-02 | -3.305E-02 | 1.4718E-02 | -4.69E-03 | 9.51E-04 | -1E-04 | 2.48E-06 | 2.93E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.11 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 6.002 mm and the rays meet; with
  the printed ones it is 5.89 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
