# Miniature camera lens, 7 elements, 4.17 mm, f/1.79

- lens: US10942336B2/table-19
- source: US10942336B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.17
- f_number: 1.79
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Camera lens assembly".
It has 7 elements and 14 aspheric surfaces. The focal length is 4.17 mm at f/1.79.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2873 behind surface 1, as printed in the patent.
- F-number 1.79 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.46.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8638 | 0.4733 | 1.54 / 56.1 | element 1, asphere |
| 2 | 3.9596 | 0.1988 | air | asphere |
| 3 | 5.2841 | 0.479 | 1.54 / 56.1 | element 2, asphere |
| 4 | -4.4598 | 0.03 | air | asphere |
| 5 | -127.3000 | 0.2599 | 1.66 / 20.4 | element 3, asphere |
| 6 | 3.1001 | 0.3344 | air | asphere |
| 7 | -49.4728 | 0.252 | 1.64 / 23.5 | element 4, asphere |
| 8 | -4.7887 | 0.07 | air | asphere |
| 9 | -3.8881 | 0.2882 | 1.64 / 23.5 | element 5, asphere |
| 10 | -7.7744 | 0.2795 | air | asphere |
| 11 | 4.6353 | 0.5054 | 1.64 / 23.5 | element 6, asphere |
| 12 | 6.0495 | 0.3032 | air | asphere |
| 13 | 2.1623 | 0.5922 | 1.54 / 56.1 | element 7, asphere |
| 14 | 1.3359 | 0.2851 | air | asphere |
| 15 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 16 | infinity | 0.5491 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -12.754 | 2.1401E-01 | -2.737E-01 | 1.607E-01 | 2.7885E-01 | -9.2629E-01 | 1.1804E+00 | -8.2224E-01 | 3.0768E-01 | -4.8368E-02 |
| 2 | -20.9505 | -3.7075E-03 | -1.1889E-01 | 2.7341E-01 | -6.1605E-01 | 9.4573E-01 | -9.0512E-01 | 5.2868E-01 | -1.7134E-01 | 2.3366E-02 |
| 3 | -17.4829 | -4.4386E-02 | 1.1337E-02 | -2.2221E-01 | 7.5126E-01 | -1.2785E+00 | 1.3986E+00 | -9.548E-01 | 3.6524E-01 | -5.9426E-02 |
| 4 | -16.1135 | -5.514E-02 | 1.5927E-01 | -7.652E-01 | 1.896E+00 | -2.7261E+00 | 2.3711E+00 | -1.2304E+00 | 3.5142E-01 | -4.2385E-02 |
| 5 | -90 | -8.1149E-02 | 3.4171E-01 | -1.428E+00 | 3.6905E+00 | -6.0562E+00 | 6.2577E+00 | -3.9378E+00 | 1.3863E+00 | -2.1058E-01 |
| 6 | -33.1413 | 6.9306E-02 | -8.0939E-02 | 1.0633E-01 | -9.3708E-02 | -5.8466E-02 | 2.9887E-01 | -3.6853E-01 | 2.1824E-01 | -5.1559E-02 |
| 7 | 99 | -4.656E-02 | -3.1477E-02 | 1.3587E-01 | -2.7138E-01 | 2.9841E-01 | -1.75E-01 | 1.367E-02 | 4.1549E-02 | -1.5133E-02 |
| 8 | -99 | -8.6436E-02 | -5.0549E-03 | -2.9597E-03 | 2.3263E-01 | -6.4365E-01 | 8.1359E-01 | -5.5072E-01 | 1.9603E-01 | -2.983E-02 |
| 9 | -99 | -8.5305E-02 | 2.1452E-03 | 1.0101E-03 | 2.3423E-01 | -6.4378E-01 | 8.136E-01 | -5.5072E-01 | 1.9603E-01 | -2.983E-02 |
| 10 | -657.5371 | -7.4388E-02 | -5.137E-02 | 7.3928E-02 | 4.387E-03 | -6.5782E-02 | 4.8712E-02 | -8.4768E-03 | -3.2444E-03 | 9.8257E-04 |
| 11 | -95.8183 | 1.8839E-01 | -4.6617E-01 | 6.4859E-01 | -7.3103E-01 | 5.9194E-01 | -3.2167E-01 | 1.0927E-01 | -2.0658E-02 | 1.6457E-03 |
| 12 | -32.883 | 3.9513E-02 | -3.3869E-02 | -3.0299E-02 | 4.0837E-02 | -2.1455E-02 | 6.0519E-03 | -8.8857E-04 | 5.2537E-05 | 1.0654E-07 |
| 13 | -2.9046 | -2.6438E-01 | 1.4452E-01 | -6.0219E-02 | 1.7658E-02 | -2.7432E-03 | 5.2366E-05 | 4.6328E-05 | -6.0041E-06 | 2.2573E-07 |
| 14 | -4.2413 | -1.2983E-01 | 7.0183E-02 | -3.0654E-02 | 9.7019E-03 | -2.1518E-03 | 3.3215E-04 | -3.4357E-05 | 2.1312E-06 | -5.9159E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.17 | mm | 0.0688 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56.1,
  1.639 for 1.64 / 23.5, 1.661 for 1.66 / 20.4 the focal length is 4.175 mm and the rays meet; with
  the printed ones it is 4.231 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
