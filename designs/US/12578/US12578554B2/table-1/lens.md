# Miniature camera lens, 6 elements, 5.5 mm

- lens: US12578554B2/table-1
- source: US12578554B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.5 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5422 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 5.29.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0613 | 0.8663 | 1.54 / 56.1 | element 1, asphere |
| 2 | 7.4110 | 0.092 | air | asphere |
| 3 | 16.4270 | 0.2975 | 1.67 / 19.2 | element 2, asphere |
| 4 | 6.6480 | 0.4091 | air | asphere |
| 5 | 30.0852 | 0.4402 | 1.54 / 56.1 | element 3, asphere |
| 6 | -54.4097 | 0.2857 | air | asphere |
| 7 | -9.5910 | 0.4847 | 1.62 / 25.9 | element 4, asphere |
| 8 | 11.3701 | 0.2967 | air | asphere |
| 9 | 5.6611 | 0.7053 | 1.54 / 56.1 | element 5, asphere |
| 10 | -3.6036 | 0.5195 | air | asphere |
| 11 | 12.1994 | 0.9207 | 1.54 / 55.7 | element 6, asphere |
| 12 | 1.8047 | 0.4112 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.6865 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0074 | -6.0552E-03 | 7.3113E-02 | -4.168E-01 | 1.5157E+00 | -3.7001E+00 | 6.2722E+00 | -7.5379E+00 | 6.4852E+00 | -3.9914E+00 | 1.7352E+00 | -5.1765E-01 | 1.002E-01 | -1.1251E-02 | 5.5107E-04 |
| 2 | 3.7742 | -3.2801E-02 | -1.1725E-01 | 1.1008E+00 | -5.6829E+00 | 1.9338E+01 | -4.5355E+01 | 7.5321E+01 | -8.9877E+01 | 7.7298E+01 | -4.7474E+01 | 2.03E+01 | -5.7387E+00 | 9.6368E-01 | -7.2757E-02 |
| 3 | 0 | -5.3518E-02 | 1.6497E-01 | -1.2913E+00 | 7.5916E+00 | -2.8683E+01 | 7.3579E+01 | -1.3259E+02 | 1.7074E+02 | -1.5784E+02 | 1.0389E+02 | -4.7501E+01 | 1.4336E+01 | -2.5673E+00 | 2.0661E-01 |
| 4 | 3.2789 | -1.77E-02 | 6.8857E-02 | -3.1582E-01 | 1.6636E+00 | -6.1489E+00 | 1.6898E+01 | -3.5678E+01 | 5.7682E+01 | -6.9847E+01 | 6.1467E+01 | -3.7811E+01 | 1.5325E+01 | -3.6645E+00 | 3.9096E-01 |
| 5 | 0 | -7.5976E-02 | 4.0155E-01 | -3.188E+00 | 1.6295E+01 | -5.6875E+01 | 1.3954E+02 | -2.4573E+02 | 3.138E+02 | -2.9059E+02 | 1.9288E+02 | -8.9267E+01 | 2.7298E+01 | -4.9456E+00 | 4.0089E-01 |
| 6 | 0 | -1.0063E-01 | 2.6276E-01 | -1.2114E+00 | 4.1858E+00 | -1.0664E+01 | 1.9929E+01 | -2.7445E+01 | 2.7827E+01 | -2.0611E+01 | 1.0963E+01 | -4.0577E+00 | 9.8761E-01 | -1.4142E-01 | 8.9811E-03 |
| 7 | 11.4219 | -1.7966E-01 | 3.5563E-01 | -1.3686E+00 | 4.4457E+00 | -1.04E+01 | 1.745E+01 | -2.1264E+01 | 1.8959E+01 | -1.2357E+01 | 5.821E+00 | -1.9292E+00 | 4.2653E-01 | -5.6448E-02 | 3.3798E-03 |
| 8 | -6.7398 | -1.7681E-01 | 1.7532E-01 | -3.4583E-01 | 6.6154E-01 | -9.3214E-01 | 9.453E-01 | -6.9437E-01 | 3.7075E-01 | -1.4333E-01 | 3.9594E-02 | -7.6095E-03 | 9.6617E-04 | -7.2874E-05 | 2.4738E-06 |
| 9 | 0.1846 | -4.8915E-02 | -9.5253E-03 | 7.7279E-03 | 4.1132E-04 | 7.9664E-04 | -3.2248E-03 | 2.9372E-03 | -1.6206E-03 | 6.1537E-04 | -1.6035E-04 | 2.7816E-05 | -3.0548E-06 | 1.9187E-07 | -5.2502E-09 |
| 10 | 0.0799 | -5.0207E-03 | -3.7031E-02 | 8.394E-02 | -1.0443E-01 | 8.4724E-02 | -4.5244E-02 | 1.6277E-02 | -4.0354E-03 | 6.9727E-04 | -8.3631E-05 | 6.8013E-06 | -3.5572E-07 | 1.0705E-08 | -1.3916E-10 |
| 11 | 2.1093 | -1.6418E-01 | 4.4596E-02 | 7.6309E-03 | -1.0091E-02 | 4.1078E-03 | -1.0465E-03 | 1.8688E-04 | -2.419E-05 | 2.2842E-06 | -1.558E-07 | 7.4735E-09 | -2.391E-10 | 4.5795E-12 | -3.9718E-14 |
| 12 | -1.0178 | -1.7178E-01 | 8.9921E-02 | -4.1148E-02 | 1.5024E-02 | -4.1405E-03 | 8.4309E-04 | -1.2635E-04 | 1.3924E-05 | -1.1226E-06 | 6.5309E-08 | -2.665E-09 | 7.2306E-11 | -1.1706E-12 | 8.5539E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.5 | mm | 0.175 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.544 for 1.54 / 56.1, 1.615 for 1.62 / 25.9 the focal length is 5.507 mm and the rays meet; with
  the printed ones it is 5.662 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
