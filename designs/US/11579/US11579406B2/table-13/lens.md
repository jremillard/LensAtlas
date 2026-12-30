# Miniature camera lens, 8 elements, 6.62 mm, f/1.8

- lens: US11579406B2/table-13
- source: US11579406B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.62
- f_number: 1.8
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 8 elements and 16 aspheric surfaces. The focal length is 6.62 mm at f/1.8, with a
half field of 41.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.692 behind surface 1, as printed in the patent.
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Half field: 41.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.6861 | 0.8373 | 1.55 / 56.1 | element 1, asphere |
| 2 | 13.2574 | 0.1572 | air | asphere |
| 3 | 94.5281 | 0.2817 | 1.55 / 56.1 | element 2, asphere |
| 4 | -76.2600 | 0.0317 | air | asphere |
| 5 | 22.8009 | 0.24 | 1.67 / 19.2 | element 3, asphere |
| 6 | 5.4125 | 0.1984 | air | asphere |
| 7 | 6.8499 | 0.3208 | 1.65 / 23.5 | element 4, asphere |
| 8 | 8.8603 | 0.4414 | air | asphere |
| 9 | -15.2381 | 0.6135 | 1.55 / 56.1 | element 5, asphere |
| 10 | -11.3369 | 0.5761 | air | asphere |
| 11 | 4.6538 | 0.4228 | 1.67 / 20.4 | element 6, asphere |
| 12 | 4.2937 | 0.4678 | air | asphere |
| 13 | 9.8803 | 0.5525 | 1.55 / 56.1 | element 7, asphere |
| 14 | -6.0535 | 1.0153 | air | asphere |
| 15 | -4.9266 | 0.5659 | 1.54 / 55.9 | element 8, asphere |
| 16 | 4.6540 | 0.2937 | air | asphere |
| 17 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 18 | infinity | 0.5738 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.4287 | -3.7236E-03 | 5.4348E-04 | -2.3658E-03 | 2.9081E-03 | -2.315E-03 | 1.0974E-03 | -3.0662E-04 | 4.6063E-05 | -2.9186E-06 |
| 2 | 0 | 4.6858E-04 | -1.5453E-03 | 1.6871E-03 | -3.4972E-03 | 3.8465E-03 | -2.2869E-03 | 7.6218E-04 | -1.3539E-04 | 1.0111E-05 |
| 3 | 0 | 1.0484E-02 | -9.0057E-03 | -1.2351E-03 | 3.9259E-03 | -1.669E-03 | -3.2847E-05 | 2.3552E-04 | -6.9439E-05 | 6.6797E-06 |
| 4 | 29.066 | -1.1558E-03 | -1.5979E-02 | 2.0017E-02 | -1.2584E-02 | 3.7745E-03 | -2.0208E-04 | -1.7008E-04 | 3.9384E-05 | -2.4876E-06 |
| 5 | 89.4773 | -1.7478E-02 | 4.3139E-03 | 2.0411E-02 | -2.3523E-02 | 1.262E-02 | -3.9525E-03 | 8.0864E-04 | -1.1713E-04 | 9.5686E-06 |
| 6 | -0.1974 | -8.7988E-03 | 6.7215E-03 | 1.3195E-02 | -2.4342E-02 | 2.1329E-02 | -1.1654E-02 | 3.8741E-03 | -6.6615E-04 | 4.1763E-05 |
| 7 | 1.7263 | -1.1532E-02 | -6.2862E-03 | -1.8402E-03 | 1.3957E-02 | -2.205E-02 | 1.8845E-02 | -9.2449E-03 | 2.4915E-03 | -2.8336E-04 |
| 8 | 10.0682 | -8.6304E-03 | -2.6508E-03 | -6.3541E-03 | 1.459E-02 | -1.6803E-02 | 1.2047E-02 | -5.2095E-03 | 1.2795E-03 | -1.3638E-04 |
| 9 | 43.7714 | -2.064E-02 | 1.0306E-02 | -3.0938E-02 | 4.5468E-02 | -4.4869E-02 | 2.8469E-02 | -1.1142E-02 | 2.4414E-03 | -2.2622E-04 |
| 10 | 0 | -3.1207E-02 | 1.0779E-02 | -1.3108E-02 | 1.0532E-02 | -6.4699E-03 | 2.7548E-03 | -7.4945E-04 | 1.1622E-04 | -7.6605E-06 |
| 11 | 0 | -4.7825E-02 | 1.5102E-02 | -6.6752E-03 | 3.038E-03 | -1.228E-03 | 3.2746E-04 | -5.1802E-05 | 4.4094E-06 | -1.548E-07 |
| 12 | -18.0637 | -1.8934E-02 | -3.2943E-03 | 3.8885E-03 | -1.4463E-03 | 2.4894E-04 | -1.5774E-05 | -9.9092E-07 | 1.9575E-07 | -7.8644E-09 |
| 13 | 0 | 1.7494E-02 | -1.1911E-02 | 3.1798E-03 | -7.7501E-04 | 1.4626E-04 | -2.0422E-05 | 1.9301E-06 | -1.0318E-07 | 2.2761E-09 |
| 14 | 0 | 4.2523E-02 | -8.0504E-03 | -4.4237E-04 | 4.4067E-04 | -9.7953E-05 | 1.2158E-05 | -8.7886E-07 | 3.4287E-08 | -5.5734E-10 |
| 15 | -1 | -6.6942E-03 | -2.6676E-03 | 1.1652E-03 | -1.7248E-04 | 1.4189E-05 | -7.1639E-07 | 2.2202E-08 | -3.897E-10 | 2.9753E-12 |
| 16 | -1 | -2.674E-02 | 3.6205E-03 | -4.0087E-04 | 3.0717E-05 | -1.4765E-06 | 3.6871E-08 | -9.8455E-11 | -1.5261E-11 | 2.2811E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.62 | mm | 0.182 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.545 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.671 for 1.67 / 19.2, 1.667 for 1.67 / 20.4 the
  focal length is 6.625 mm and the rays meet; with the printed ones it is 6.451 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
