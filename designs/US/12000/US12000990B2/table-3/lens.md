# Miniature camera lens, 10 elements, 7.13 mm

- lens: US12000990B2/table-3
- source: US12000990B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.13
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 10 elements and 20 aspheric surfaces. The focal length is 7.13 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.24 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 6.35.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.6831 | 0.6818 | 1.55 / 56.1 | element 1, asphere |
| 2 | 109.2757 | 0.05 | air | asphere |
| 3 | 13.7175 | 0.21 | 1.55 / 56.1 | element 2, asphere |
| 4 | 7.5240 | 0.2614 | air | asphere |
| 5 | 7.4586 | 0.21 | 1.64 / 23.3 | element 3, asphere |
| 6 | 3.5401 | 0.2216 | air | asphere |
| 7 | 5.9636 | 0.6634 | 1.55 / 56.1 | element 4, asphere |
| 8 | 16.7713 | 0.3044 | air | asphere |
| 9 | 8.6949 | 0.7469 | 1.55 / 56.1 | element 5, asphere |
| 10 | -24.0213 | 0.5982 | air | asphere |
| 11 | -3.1240 | 0.2562 | 1.64 / 23.3 | element 6, asphere |
| 12 | -6.2595 | 0.1147 | air | asphere |
| 13 | 5.8119 | 0.6324 | 1.55 / 56.1 | element 7, asphere |
| 14 | -22.5078 | 0.5846 | air | asphere |
| 15 | -7.6167 | 0.5953 | 1.55 / 56.1 | element 8, asphere |
| 16 | -2.0832 | 0.1381 | air | asphere |
| 17 | -85.8487 | 0.2609 | 1.55 / 56.1 | element 9, asphere |
| 18 | 6.9983 | 0.3282 | air | asphere |
| 19 | 14.9499 | 0.3657 | 1.55 / 56.1 | element 10, asphere |
| 20 | 1.6104 | 0.6287 | air | asphere |
| 21 | infinity | 0.25 | 1.52 / 64.2 | filter or cover glass |
| 22 | infinity | 0.5498 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -5.3502 | 1.6923E-02 | -1.7847E-02 | 2.0538E-02 | -1.3781E-02 | 4.5218E-03 | -6.8767E-04 | 2.9719E-05 | 0 |
| 2 | -99 | -5.023E-03 | 4.2397E-03 | 7.6378E-03 | -1.3987E-02 | 7.6633E-03 | -1.8919E-03 | 1.7527E-04 | 0 |
| 3 | 48.1553 | -5.9182E-03 | 4.4325E-03 | 1.3737E-02 | -1.8001E-02 | 9.462E-03 | -2.2675E-03 | 2.0271E-04 | 0 |
| 4 | 11.8544 | -1.5918E-02 | 1.8072E-02 | -1.9288E-02 | 1.3919E-02 | -4.9046E-03 | 8.071E-04 | -5.007E-05 | 0 |
| 5 | -17.666 | -3.0942E-02 | 1.7855E-02 | -2.0063E-02 | 1.5862E-02 | -6.1322E-03 | 1.02E-03 | -5.1974E-05 | 0 |
| 6 | -5.7152 | -1.8917E-02 | 1.806E-02 | -1.7412E-02 | 1.2455E-02 | -4.921E-03 | 9.5681E-04 | -7.2208E-05 | 0 |
| 7 | -1.0746 | -3.5387E-03 | 4.4254E-03 | -3.7084E-03 | 1.5561E-03 | -3.8023E-04 | 4.2709E-05 | -1.3441E-06 | 0 |
| 8 | -63.1954 | -1.7169E-02 | 4.8983E-03 | 5.494E-04 | -1.5033E-03 | 5.9903E-04 | -1.0761E-04 | 7.3318E-06 | 0 |
| 9 | -35.6372 | -1.8235E-02 | 6.8923E-03 | -7.3133E-03 | 3.9489E-03 | -1.2491E-03 | 2.2663E-04 | -2.175E-05 | 8.511E-07 |
| 10 | 83.2162 | -1.4373E-02 | -2.6152E-03 | 2.4573E-03 | -1.6534E-03 | 5.6163E-04 | -1.0151E-04 | 9.0971E-06 | -2.9507E-07 |
| 11 | -1.8873 | 2.332E-02 | -6.5709E-03 | 7.9472E-04 | -1.5724E-04 | 6.3304E-05 | -1.3755E-05 | 1.5507E-06 | -7.2915E-08 |
| 12 | -4.2934 | 1.1714E-02 | -5.5949E-03 | 2.4459E-03 | -1.0642E-03 | 3.0209E-04 | -4.926E-05 | 4.3217E-06 | -1.5833E-07 |
| 13 | -2.4739 | -1.1992E-02 | -2.1187E-03 | 2.1693E-03 | -1.0662E-03 | 2.7705E-04 | -3.8831E-05 | 2.7653E-06 | -7.8591E-08 |
| 14 | 36.482 | 2.592E-03 | 1.7128E-03 | -2.9178E-03 | 1.0815E-03 | -2.0731E-04 | 2.3066E-05 | -1.4192E-06 | 3.7348E-08 |
| 15 | 4.192 | -9.1577E-03 | 1.4309E-02 | -8.3642E-03 | 2.3999E-03 | -3.8546E-04 | 3.5196E-05 | -1.7083E-06 | 3.4253E-08 |
| 16 | -6.0209 | -3.9107E-03 | 4.8954E-03 | -2.4839E-03 | 6.5277E-04 | -9.2228E-05 | 7.1145E-06 | -2.8309E-07 | 4.5571E-09 |
| 17 | 99 | -8.6145E-03 | -6.5941E-03 | 3.0303E-03 | -7.1235E-04 | 9.87E-05 | -7.9404E-06 | 3.4283E-07 | -6.1363E-09 |
| 18 | -5.0924 | -1.0617E-02 | 1.411E-03 | -1.2721E-04 | 6.5451E-06 | -1.4414E-07 | -1.7409E-09 | 1.3589E-10 | -1.7241E-12 |
| 19 | 7.0434 | -2.2447E-02 | 4.2545E-03 | -4.1338E-04 | 2.1451E-05 | -4.9528E-07 | -3.323E-09 | 4.0158E-10 | -5.8066E-12 |
| 20 | -4.6036 | -2.2871E-02 | 3.9727E-03 | -4.5575E-04 | 3.3095E-05 | -1.4535E-06 | 3.4981E-08 | -3.6595E-10 | 4.791E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.13 | mm | 0.174 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1
  the focal length is 7.133 mm and the rays meet; with the printed ones it is 6.969 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
