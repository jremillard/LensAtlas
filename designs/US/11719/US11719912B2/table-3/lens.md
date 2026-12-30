# Wide-angle lens, 6 elements, 2.65 mm, f/2.43

- lens: US11719912B2/table-3
- source: US11719912B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.65
- f_number: 2.43
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system". It
has 6 elements and 12 aspheric surfaces. The focal length is 2.65 mm at f/1.09, with a half field of
65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.43 (focal length divided by entrance pupil diameter).
- Half field: 65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -92.5717 | 0.65 | 1.54 / 55.9 | element 1, asphere |
| 2 | 2.1280 | 1.0873 | air | asphere |
| 3 | 5.3572 | 1.3743 | 1.65 / 23.5 | element 2, asphere |
| 4 | 6.8961 | 0.2393 | air | asphere |
| 5 | infinity | -0.1558 | air | stop |
| 6 | 1.8106 | 0.9907 | 1.55 / 56.1 | element 3, asphere |
| 7 | -5.8997 | 0.1124 | air | asphere |
| 8 | -27.2217 | 0.41 | 1.67 / 20.3 | element 4, asphere |
| 9 | 7.1353 | 0.038 | air | asphere |
| 10 | 13.5590 | 1.1092 | 1.55 / 56.1 | element 5, asphere |
| 11 | -3.3270 | 0.6301 | air | asphere |
| 12 | 1.9565 | 0.6982 | 1.54 / 55.9 | element 6, asphere |
| 13 | 1.2786 | 0.8063 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 44.5047 | 3.6098E-02 | -1.1235E-02 | 2.4402E-03 | -3.6916E-04 | 3.6658E-05 | -2.1052E-06 | 5.2314E-08 |
| 2 | -1.0974 | 5.8864E-02 | -1.4631E-03 | -5.0635E-03 | -7.147E-04 | 2.2343E-03 | -1.0048E-03 | 1.3568E-04 |
| 3 | 0.9389 | -2.5652E-02 | -2.0035E-03 | -9.6416E-03 | 9.3691E-03 | -5.9584E-03 | 2.2326E-03 | -3.1746E-04 |
| 4 | -80 | -6.7475E-02 | 9.6039E-02 | -5.2304E-02 | -1.609E-01 | 5.0011E-01 | -5.1529E-01 | 1.9867E-01 |
| 6 | -0.9063 | -7.2246E-02 | 2.4821E-01 | -6.5138E-01 | 1.5321E+00 | -2.2799E+00 | 1.9044E+00 | -6.6035E-01 |
| 7 | -10.1837 | -1.5088E-01 | -2.3377E-01 | 1.1682E+00 | -2.8058E+00 | 4.0951E+00 | -3.2218E+00 | 1.0865E+00 |
| 8 | -60.8933 | -2.4968E-01 | -2.4204E-01 | 8.4211E-01 | -1.4899E+00 | 1.9362E+00 | -1.4846E+00 | 4.9406E-01 |
| 9 | -21.8775 | 2.5858E-04 | -4.6811E-01 | 9.5813E-01 | -8.9177E-01 | 4.5601E-01 | -1.2089E-01 | 1.248E-02 |
| 10 | -38.0669 | 9.8438E-02 | -5.0444E-01 | 9.2559E-01 | -8.8914E-01 | 4.8141E-01 | -1.3913E-01 | 1.6725E-02 |
| 11 | -0.0189 | -5.537E-02 | 6.5028E-02 | -5.847E-02 | 3.9358E-02 | -1.7526E-02 | 4.4183E-03 | -4.5767E-04 |
| 12 | -9.9569 | -5.3005E-02 | -5.7458E-02 | 3.4518E-02 | -9.2845E-03 | 6.277E-05 | 4.8227E-04 | -6.4029E-05 |
| 13 | -1.9182 | -1.0422E-01 | 3.3667E-02 | -7.3646E-03 | 1.0629E-03 | -9.7257E-05 | 5.0883E-06 | -1.166E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.65 | mm | 0.0427 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 65 deg | 4.09 | mm | 0.0818 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.3 the focal length is 2.655 mm
  and the rays meet; with the printed ones it is 2.614 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
