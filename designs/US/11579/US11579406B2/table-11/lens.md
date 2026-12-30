# Miniature camera lens, 8 elements, 6.66 mm, f/1.74

- lens: US11579406B2/table-11
- source: US11579406B2
- example: Table 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.66
- f_number: 1.74
- half_field_deg: 41.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 8 elements and 16 aspheric surfaces. The focal length is 6.66 mm at f/1.74, with a
half field of 41.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7244 behind surface 1, as printed in the patent.
- F-number 1.74 (focal length divided by entrance pupil diameter).
- Half field: 41.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.6611 | 0.9077 | 1.55 / 56.1 | element 1, asphere |
| 2 | 18.9867 | 0.05 | air | asphere |
| 3 | 17.1904 | 0.2334 | 1.55 / 56.1 | element 2, asphere |
| 4 | 11.2941 | 0.051 | air | asphere |
| 5 | 13.0870 | 0.28 | 1.67 / 19.2 | element 3, asphere |
| 6 | 4.8858 | 0.1824 | air | asphere |
| 7 | 5.5877 | 0.3409 | 1.65 / 23.5 | element 4, asphere |
| 8 | 7.2714 | 0.4973 | air | asphere |
| 9 | -18.5703 | 0.6327 | 1.55 / 56.1 | element 5, asphere |
| 10 | -12.6557 | 0.5644 | air | asphere |
| 11 | 5.0441 | 0.465 | 1.67 / 20.4 | element 6, asphere |
| 12 | 4.4751 | 0.4159 | air | asphere |
| 13 | 11.3200 | 0.7261 | 1.55 / 56.1 | element 7, asphere |
| 14 | -5.2149 | 0.7847 | air | asphere |
| 15 | -6.2759 | 0.6297 | 1.54 / 55.9 | element 8, asphere |
| 16 | 3.8185 | 0.3044 | air | asphere |
| 17 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 18 | infinity | 0.5846 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.1505 | -1.5427E-03 | -1.0518E-03 | 7.5507E-04 | -4.0269E-04 | -2.9619E-05 | 8.2911E-05 | -2.8787E-05 | 3.3586E-06 | -8.4042E-08 |
| 2 | 0 | -4.9928E-03 | 1.4852E-02 | -2.2292E-02 | 1.936E-02 | -1.033E-02 | 3.4126E-03 | -6.8069E-04 | 7.4997E-05 | -3.4952E-06 |
| 3 | 0 | -3.7808E-03 | 1.9992E-02 | -3.4799E-02 | 3.1753E-02 | -1.7183E-02 | 5.6998E-03 | -1.1363E-03 | 1.2595E-04 | -6.0941E-06 |
| 4 | -1.4602 | -1.9064E-02 | 3.1355E-02 | -7.2328E-02 | 8.6414E-02 | -5.903E-02 | 2.4351E-02 | -6.0186E-03 | 8.2175E-04 | -4.7759E-05 |
| 5 | 16.7925 | -1.6887E-02 | 2.942E-02 | -5.5938E-02 | 6.843E-02 | -4.9058E-02 | 2.1178E-02 | -5.4183E-03 | 7.5515E-04 | -4.4015E-05 |
| 6 | 1.4037 | -7.5857E-03 | 1.9006E-02 | -2.9515E-02 | 3.735E-02 | -3.1492E-02 | 1.6799E-02 | -5.5318E-03 | 1.0524E-03 | -8.768E-05 |
| 7 | -1.2372 | -1.5087E-02 | 1.1923E-03 | -7.9116E-04 | -1.4134E-03 | 1.2554E-03 | 3.8067E-05 | -4.5135E-04 | 2.3812E-04 | -3.7996E-05 |
| 8 | 11.4948 | -1.2377E-02 | 2.1703E-03 | -7.0602E-03 | 9.09E-03 | -7.331E-03 | 3.8543E-03 | -1.2257E-03 | 2.4711E-04 | -2.5929E-05 |
| 9 | 51.386 | -1.742E-02 | 4.9608E-03 | -1.6739E-02 | 2.6427E-02 | -2.805E-02 | 1.8652E-02 | -7.4894E-03 | 1.6597E-03 | -1.5432E-04 |
| 10 | 0 | -2.7698E-02 | 9.6764E-03 | -1.2804E-02 | 1.2079E-02 | -8.2103E-03 | 3.6258E-03 | -9.837E-04 | 1.4899E-04 | -9.5548E-06 |
| 11 | 0 | -3.7218E-02 | 3.3705E-03 | 2.4319E-03 | -1.6607E-03 | 4.2383E-04 | -5.1809E-05 | 1.3151E-06 | 3.339E-07 | -2.3969E-08 |
| 12 | -15.8798 | -8.7748E-03 | -1.2505E-02 | 8.972E-03 | -3.3414E-03 | 7.5754E-04 | -1.0953E-04 | 9.8975E-06 | -5.0868E-07 | 1.133E-08 |
| 13 | 0 | 2.2699E-02 | -1.5504E-02 | 4.1926E-03 | -8.4527E-04 | 1.1628E-04 | -1.148E-05 | 8.7087E-07 | -4.3677E-08 | 9.7831E-10 |
| 14 | 0 | 4.4036E-02 | -1.0194E-02 | 6.1446E-04 | 1.7733E-04 | -5.8166E-05 | 8.2906E-06 | -6.4117E-07 | 2.5901E-08 | -4.2851E-10 |
| 15 | 0 | -1.393E-02 | -8.3354E-04 | 8.0414E-04 | -1.2285E-04 | 9.8274E-06 | -4.7432E-07 | 1.3941E-08 | -2.3081E-10 | 1.6541E-12 |
| 16 | -1 | -3.8646E-02 | 7.4231E-03 | -1.2114E-03 | 1.3972E-04 | -1.0716E-05 | 5.2744E-07 | -1.587E-08 | 2.6486E-10 | -1.8788E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.66 | mm | 0.176 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.545 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.671 for 1.67 / 19.2, 1.667 for 1.67 / 20.4 the
  focal length is 6.666 mm and the rays meet; with the printed ones it is 6.497 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
