# Miniature camera lens, 10 elements, 7.29 mm

- lens: US12124008B2/table-16
- source: US12124008B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 10
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.29
- half_field_deg: 40.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 10 elements and 19 aspheric surfaces. The focal length is 7.29 mm, with a half
field of 40.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7522 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5702 | 0.9091 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.0566 | 0.0977 | air | asphere |
| 3 | 18.4751 | 0.3098 | 1.67 / 20.4 | element 2, asphere |
| 4 | 20.8125 | 0.0402 | air | asphere |
| 5 | 8.9203 | 0.28 | 1.68 / 19.2 | element 3, asphere |
| 6 | 5.2066 | 0.3916 | air | asphere |
| 7 | -200.0000 | 0.5557 | 1.55 / 56.1 | element 4, asphere |
| 8 | -8.4574 | 0.1731 | air | asphere |
| 9 | -7.6996 | 0.3411 | 1.67 / 20.4 | element 5, asphere |
| 10 | -53.2393 | 0.1513 | air | asphere |
| 11 | 30.4481 | 0.36 | 1.65 / 23.5 | element 6, asphere |
| 12 | 150.0000 | 0.15 | air | asphere |
| 13 | -6.7651 | 0.36 | 1.65 / 23.5 | element 7, conic |
| 14 | -6.1631 | 0.1002 | air | asphere |
| 15 | -23.4056 | 0.36 | 1.65 / 23.5 | element 8, asphere |
| 16 | -20.0865 | 0.4783 | air | asphere |
| 17 | 8.6594 | 0.6638 | 1.55 / 56.1 | element 9, asphere |
| 18 | -65.0405 | 1.0613 | air | asphere |
| 19 | -17.2254 | 0.619 | 1.54 / 55.7 | element 10, asphere |
| 20 | 3.4250 | 0.574 | air | asphere |
| 21 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 22 | infinity | 0.3135 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.2877 | 9.9204E-03 | 5.0339E-04 | 3.7956E-04 | -4.5816E-04 | 3.9451E-04 | -2.0497E-04 | 6.1134E-05 | -9.4689E-06 | 5.4798E-07 |
| 2 | -2.207 | -4.7725E-03 | 8.5339E-04 | 8.8318E-04 | -4.1343E-04 | 9.5521E-05 | -1.386E-04 | 1.3729E-04 | -5.221E-05 | 6.8054E-06 |
| 3 | 89.9947 | 1.3626E-03 | 8.4455E-04 | -2.3314E-03 | 5.2057E-03 | -5.6045E-03 | 3.2422E-03 | -1.0203E-03 | 1.5609E-04 | -8.0691E-06 |
| 4 | 82.8955 | 1.1858E-02 | -1.19E-02 | 7.2872E-03 | 3.0804E-03 | -1.1027E-02 | 9.6629E-03 | -4.1515E-03 | 8.8234E-04 | -7.2735E-05 |
| 5 | 6.2238 | -8.5948E-03 | -5.2531E-03 | 2.0098E-03 | 1.2431E-02 | -2.0314E-02 | 1.5576E-02 | -6.4376E-03 | 1.3681E-03 | -1.1617E-04 |
| 6 | -2.1161 | -8.7439E-03 | 2.7786E-03 | 5.7936E-03 | -9.7174E-03 | 1.2038E-02 | -9.115E-03 | 4.2434E-03 | -1.0897E-03 | 1.1849E-04 |
| 7 | 95.7783 | -8.3165E-03 | -5.0089E-03 | 3.7157E-03 | -4.9415E-03 | 4.0744E-03 | -1.9325E-03 | 5.5533E-04 | -6.4177E-05 | -2.7186E-06 |
| 8 | 0.6699 | -7.0062E-03 | -1.4001E-02 | 1.0469E-02 | -7.7003E-03 | 3.6409E-03 | -1.0444E-03 | 2.7361E-04 | -6.9953E-05 | 6.8365E-06 |
| 9 | -4.508 | -1.6101E-02 | -2.2083E-02 | 2.0406E-02 | -1.7811E-02 | 1.2492E-02 | -6.9583E-03 | 2.8215E-03 | -6.9792E-04 | 7.4712E-05 |
| 10 | -18.4398 | -2.6795E-02 | 1.5474E-03 | -1.4334E-02 | 2.0358E-02 | -1.6225E-02 | 7.715E-03 | -2.1782E-03 | 3.3866E-04 | -2.2143E-05 |
| 11 | 87.5914 | -5.0301E-02 | 2.8084E-02 | -3.7642E-02 | 3.4546E-02 | -2.1078E-02 | 8.468E-03 | -2.243E-03 | 3.9203E-04 | -4.2258E-05 |
| 12 | -62.7085 | -4.2448E-02 | 2.2309E-02 | -2.1806E-02 | 1.5829E-02 | -7.5763E-03 | 2.4209E-03 | -5.0258E-04 | 6.5028E-05 | -4.8441E-06 |
| 13 | 2.687 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | -3.0859 | 5.544E-03 | -1.1757E-02 | 9.1652E-03 | -3.265E-03 | 5.6645E-04 | -3.2319E-05 | -4.1922E-06 | 7.5891E-07 | -3.483E-08 |
| 15 | 42.2092 | 6.6742E-03 | -1.3919E-02 | 8.237E-03 | -2.4223E-03 | 3.7494E-04 | -2.6322E-05 | -1.0936E-07 | 1.2156E-07 | -4.9642E-09 |
| 16 | 38.9016 | 2.9731E-03 | -5.7112E-03 | 2.8886E-03 | -7.1034E-04 | 8.1703E-05 | -1.5268E-06 | -6.1207E-07 | 5.9948E-08 | -1.7747E-09 |
| 17 | 4.0085 | -1.3828E-02 | -1.4172E-03 | 2.2674E-04 | 2.1512E-04 | -1.2117E-04 | 3.2345E-05 | -5.5211E-06 | 6.2365E-07 | -4.42E-08 |
| 18 | 86.5581 | -5.3772E-03 | -4.1344E-04 | -4.2079E-04 | 2.4226E-04 | -5.0328E-05 | 5.4482E-06 | -3.2568E-07 | 1.018E-08 | -1.2992E-10 |
| 19 | 4.2045 | -5.7263E-02 | 2.0608E-02 | -5.6281E-03 | 1.0799E-03 | -1.3047E-04 | 8.8569E-06 | -1.6246E-07 | -2.6811E-08 | 2.7848E-09 |
| 20 | -12.2931 | -2.9665E-02 | 1.0566E-02 | -2.8107E-03 | 5.4898E-04 | -7.9015E-05 | 8.405E-06 | -6.6041E-07 | 3.8067E-08 | -1.5846E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.29 | mm | 0.129 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 7.291 mm
  and the rays meet; with the printed ones it is 7.171 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
