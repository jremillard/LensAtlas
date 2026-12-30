# Miniature camera lens, 10 elements, 7.28 mm

- lens: US12124008B2/table-4
- source: US12124008B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 10
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.28
- half_field_deg: 40.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 10 elements and 19 aspheric surfaces. The focal length is 7.28 mm, with a half
field of 40.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7444 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5703 | 0.9055 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.2412 | 0.0946 | air | asphere |
| 3 | 18.9866 | 0.28 | 1.67 / 20.4 | element 2, asphere |
| 4 | 16.5699 | 0.04 | air | asphere |
| 5 | 7.7743 | 0.2803 | 1.68 / 19.2 | element 3, asphere |
| 6 | 5.0518 | 0.3767 | air | asphere |
| 7 | 1277.4121 | 0.5746 | 1.55 / 56.1 | element 4, asphere |
| 8 | -8.9123 | 0.1824 | air | asphere |
| 9 | -7.6155 | 0.34 | 1.67 / 20.4 | element 5, asphere |
| 10 | -43.8403 | 0.1559 | air | asphere |
| 11 | 39.5751 | 0.36 | 1.65 / 23.5 | element 6, asphere |
| 12 | -194.1623 | 0.15 | air | asphere |
| 13 | -6.6471 | 0.36 | 1.65 / 23.5 | element 7, conic |
| 14 | -5.8495 | 0.1 | air | asphere |
| 15 | -19.4966 | 0.36 | 1.65 / 23.5 | element 8, asphere |
| 16 | -22.2945 | 0.4868 | air | asphere |
| 17 | 8.4072 | 0.6615 | 1.55 / 56.1 | element 9, asphere |
| 18 | -54.8111 | 1.0453 | air | asphere |
| 19 | -17.0602 | 0.6142 | 1.54 / 55.7 | element 10, asphere |
| 20 | 3.3875 | 0.5851 | air | asphere |
| 21 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 22 | infinity | 0.3248 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.289 | 9.9794E-03 | 5.3445E-04 | 2.5409E-04 | -1.8176E-04 | 1.0153E-04 | -2.9625E-05 | 1.1127E-06 | 1.6031E-06 | -3.1693E-07 |
| 2 | -2.3469 | -6.2636E-03 | 3.3606E-03 | -1.4201E-03 | 1.1219E-03 | -5.2359E-04 | -4.8049E-05 | 1.6338E-04 | -6.5026E-05 | 8.376E-06 |
| 3 | 90 | 3.7094E-04 | 4.5527E-03 | -6.5916E-03 | 8.2703E-03 | -6.9337E-03 | 3.5072E-03 | -1.0027E-03 | 1.3806E-04 | -5.5855E-06 |
| 4 | 80.1915 | 1.0287E-02 | -4.4611E-03 | -9.4107E-03 | 2.4413E-02 | -2.8162E-02 | 1.8329E-02 | -6.8028E-03 | 1.3246E-03 | -1.0311E-04 |
| 5 | 7.157 | -9.2172E-03 | -3.8531E-04 | -1.1068E-02 | 3.0849E-02 | -3.5796E-02 | 2.3619E-02 | -8.9248E-03 | 1.7804E-03 | -1.4383E-04 |
| 6 | -2.026 | -8.3277E-03 | 2.5726E-03 | 4.7398E-03 | -8.0307E-03 | 1.1022E-02 | -9.0577E-03 | 4.4859E-03 | -1.2009E-03 | 1.3371E-04 |
| 7 | 95.7783 | -8.9493E-03 | -2.9249E-03 | -9.1099E-04 | 1.6161E-03 | -1.846E-03 | 1.4493E-03 | -6.3511E-04 | 1.7457E-04 | -2.367E-05 |
| 8 | -0.0765 | -7.7095E-03 | -1.3242E-02 | 1.1522E-02 | -1.1186E-02 | 7.7075E-03 | -3.6487E-03 | 1.2381E-03 | -2.6206E-04 | 2.2615E-05 |
| 9 | -4.4371 | -1.6434E-02 | -2.1818E-02 | 2.1649E-02 | -2.1498E-02 | 1.6488E-02 | -9.2744E-03 | 3.5957E-03 | -8.3762E-04 | 8.5076E-05 |
| 10 | 17.6514 | -2.6007E-02 | -5.0638E-04 | -1.019E-02 | 1.5319E-02 | -1.2796E-02 | 6.3543E-03 | -1.8662E-03 | 3.0069E-04 | -2.0255E-05 |
| 11 | 90 | -4.9528E-02 | 2.4518E-02 | -3.2258E-02 | 3.0635E-02 | -2.0079E-02 | 8.9149E-03 | -2.6862E-03 | 5.4244E-04 | -6.6539E-05 |
| 12 | 31.636 | -4.1176E-02 | 1.7811E-02 | -1.5449E-02 | 1.0676E-02 | -4.8407E-03 | 1.4307E-03 | -2.617E-04 | 2.7886E-05 | -1.6135E-06 |
| 13 | 2.8588 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | -2.8402 | 4.8396E-03 | -1.036E-02 | 7.9509E-03 | -2.6999E-03 | 4.1081E-04 | -6.1502E-06 | -6.8743E-06 | 9.2031E-07 | -3.9541E-08 |
| 15 | 33.3356 | 7.5041E-03 | -1.434E-02 | 9.003E-03 | -2.8863E-03 | 5.185E-04 | -5.2024E-05 | 2.6004E-06 | -3.5303E-08 | -1.1013E-09 |
| 16 | 42.054 | 2.8531E-03 | -5.9326E-03 | 3.3484E-03 | -9.6087E-04 | 1.4946E-04 | -1.19E-05 | 2.9693E-07 | 1.77E-08 | -9.7637E-10 |
| 17 | 3.8927 | -1.434E-02 | -9.345E-04 | -1.8305E-04 | 3.9261E-04 | -1.6803E-04 | 4.0664E-05 | -6.5525E-06 | 7.1217E-07 | -4.9196E-08 |
| 18 | 54.0739 | -5.2723E-03 | -1.5372E-04 | -6.8942E-04 | 3.3781E-04 | -6.7846E-05 | 7.2891E-06 | -4.3765E-07 | 1.3852E-08 | -1.8024E-10 |
| 19 | 4.3543 | -5.861E-02 | 2.1637E-02 | -6.1133E-03 | 1.2187E-03 | -1.5479E-04 | 1.1517E-05 | -3.3909E-07 | -2.0957E-08 | 2.8337E-09 |
| 20 | -12.2478 | -3.0342E-02 | 1.1014E-02 | -2.9948E-03 | 5.9654E-04 | -8.7069E-05 | 9.3367E-06 | -7.3588E-07 | 4.2391E-08 | -1.759E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.28 | mm | 0.122 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the
  focal length is 7.278 mm and the rays meet; with the printed ones it is 7.169 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
