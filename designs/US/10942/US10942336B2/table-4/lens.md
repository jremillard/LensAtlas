# Miniature camera lens, 7 elements, 4.43 mm, f/1.82

- lens: US10942336B2/table-4
- source: US10942336B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.43
- f_number: 1.82
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Camera lens assembly".
It has 7 elements and 14 aspheric surfaces. The focal length is 4.43 mm at f/1.82.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3038 behind surface 1, as printed in the patent.
- F-number 1.82 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.26.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8373 | 0.4302 | 1.54 / 56.1 | element 1, asphere |
| 2 | 4.7334 | 0.1946 | air | asphere |
| 3 | 5.9592 | 0.3931 | 1.54 / 56.1 | element 2, asphere |
| 4 | -7.2524 | 0.03 | air | asphere |
| 5 | 10.1764 | 0.3 | 1.66 / 20.4 | element 3, asphere |
| 6 | 2.8815 | 0.3183 | air | asphere |
| 7 | -551.3502 | 0.2723 | 1.64 / 23.5 | element 4, asphere |
| 8 | 30.2473 | 0.0667 | air | asphere |
| 9 | 2663.1609 | 0.6166 | 1.64 / 23.5 | element 5, asphere |
| 10 | -25.1474 | 0.2737 | air | asphere |
| 11 | 5.9495 | 0.5618 | 1.64 / 23.5 | element 6, asphere |
| 12 | 5.8244 | 0.1882 | air | asphere |
| 13 | 2.3836 | 0.6441 | 1.54 / 56.1 | element 7, asphere |
| 14 | 1.5234 | 0.2599 | air | asphere |
| 15 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 16 | infinity | 0.537 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -12.1155 | 2.2038E-01 | -3.1805E-01 | 3.7621E-01 | -3.034E-01 | 1.9472E-02 | 2.2783E-01 | -2.4156E-01 | 1.112E-01 | -1.981E-02 |
| 2 | -21.6064 | -9.8786E-03 | -6.3294E-02 | 1.0489E-02 | 9.8522E-02 | -2.4856E-01 | 3.4568E-01 | -2.7293E-01 | 1.148E-01 | -1.971E-02 |
| 3 | -20.3308 | -4.1962E-02 | -3.0517E-02 | 5.4386E-03 | 4.4804E-02 | 5.0343E-02 | -1.3334E-01 | 9.9013E-02 | -3.3937E-02 | 5.3205E-03 |
| 4 | -21.6249 | -5.3223E-02 | 1.0953E-01 | -3.3064E-01 | 4.6935E-01 | -1.615E-01 | -4.0426E-01 | 5.7571E-01 | -3.027E-01 | 5.9757E-02 |
| 5 | 70.2899 | -8.44E-02 | 2.3086E-01 | -6.7855E-01 | 1.2852E+00 | -1.6206E+00 | 1.2814E+00 | -5.7881E-01 | 1.3345E-01 | -1.2404E-02 |
| 6 | -25.2977 | 8.1074E-02 | -8.7457E-02 | 2.227E-02 | 3.6184E-01 | -1.2835E+00 | 2.2253E+00 | -2.1398E+00 | 1.1033E+00 | -2.3675E-01 |
| 7 | -99 | -7.0234E-02 | 6.8646E-02 | -3.1144E-01 | 1.1388E+00 | -2.5993E+00 | 3.5698E+00 | -2.9168E+00 | 1.3099E+00 | -2.4787E-01 |
| 8 | -99 | -8.2703E-02 | -6.1543E-03 | -3.6099E-03 | 2.3308E-01 | -6.4321E-01 | 8.1359E-01 | -5.5072E-01 | 1.9603E-01 | -2.983E-02 |
| 9 | -99 | -8.8292E-02 | 2.3895E-03 | 1.3723E-03 | 2.3408E-01 | -6.4382E-01 | 8.136E-01 | -5.5072E-01 | 1.9603E-01 | -2.983E-02 |
| 10 | -277.1122 | -7.3922E-02 | 1.8876E-02 | -9.2756E-02 | 2.3525E-01 | -2.7587E-01 | 1.7827E-01 | -6.2121E-02 | 1.0266E-02 | -5.4275E-04 |
| 11 | -151.1177 | 1.8245E-01 | -4.6463E-01 | 6.486E-01 | -7.3106E-01 | 5.9193E-01 | -3.2167E-01 | 1.0927E-01 | -2.0658E-02 | 1.6457E-03 |
| 12 | -36.6062 | 4.889E-02 | -5.2792E-02 | -5.5687E-03 | 2.4017E-02 | -1.4833E-02 | 4.7007E-03 | -8.2404E-04 | 7.4174E-05 | -2.5891E-06 |
| 13 | -2.3488 | -2.5868E-01 | 1.5267E-01 | -7.3534E-02 | 2.7463E-02 | -7.0414E-03 | 1.1815E-03 | -1.2548E-04 | 7.8099E-06 | -2.2284E-07 |
| 14 | -4.5906 | -1.2228E-01 | 6.3629E-02 | -2.7404E-02 | 8.4233E-03 | -1.777E-03 | 2.5854E-04 | -2.5458E-05 | 1.5384E-06 | -4.2624E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.43 | mm | 0.0828 | printed | TABLE-US-00009 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** the patent prints the lens of embodiment 3 (Table 7) as Table 4, with the
  focal lengths of Table 9. Table 5 with the aspheric terms and Table 6 with a focal length of 4.32
  mm belong to another lens, whose radii are not printed. So the rays do not meet here.
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (4.502 mm) can differ a little from the printed one.
