# Miniature camera lens, 6 elements, 6.1 mm, f/2.04

- lens: US12044827B2/example-1
- source: US12044827B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.1
- f_number: 2.04
- half_field_deg: 22.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6.1 mm at f/2.04, with a
half field of 22.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6848 behind surface 1, as printed in the patent.
- F-number 2.04 (focal length divided by entrance pupil diameter).
- Half field: 22.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9062 | 1.0357 | 1.55 / 56.1 | element 1, asphere |
| 2 | -19.5497 | 0.03 | air | asphere |
| 3 | 40.4428 | 0.33 | 1.68 / 19.2 | element 2, asphere |
| 4 | 100.0000 | 0.1399 | air | asphere |
| 5 | infinity | 0.0521 | air |  |
| 6 | -3.7312 | 0.3005 | 1.55 / 56.1 | element 3, asphere |
| 7 | 33.2066 | 0.3759 | air | asphere |
| 8 | 11.3197 | 0.279 | 1.68 / 19.2 | element 4, asphere |
| 9 | 5.1933 | 0.7869 | air | asphere |
| 10 | 5.8259 | 0.5013 | 1.55 / 56.1 | element 5, asphere |
| 11 | 2.9864 | 0.5211 | air | asphere |
| 12 | 3.9688 | 0.5876 | 1.68 / 19.2 | element 6, asphere |
| 13 | 3.8435 | 0.3023 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.5343 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -3.431 | 5.8559E-02 | -1.7498E-02 | 2.028E-02 | -2.1356E-02 | 1.5967E-02 | -7.0539E-03 | 1.5656E-03 | -8.0141E-05 | -1.9842E-05 |
| 2 | 50 | -1.8307E-01 | 6.1957E-01 | -1.1906E+00 | 1.6115E+00 | -1.514E+00 | 9.5911E-01 | -3.8908E-01 | 9.0873E-02 | -9.2543E-03 |
| 3 | -99 | -1.7548E-01 | 5.3909E-01 | -1.109E+00 | 1.57E+00 | -1.5079E+00 | 9.6711E-01 | -3.9591E-01 | 9.3245E-02 | -9.5743E-03 |
| 4 | -99 | 1.0375E-01 | -7.096E-02 | -3.118E-01 | 8.0482E-01 | -9.1665E-01 | 6.1984E-01 | -2.5859E-01 | 6.1379E-02 | -6.2765E-03 |
| 6 | -92.7156 | 3.3234E-01 | -4.0188E-01 | 6.7934E-02 | 5.6471E-01 | -8.0662E-01 | 5.3321E-01 | -1.7112E-01 | 1.2609E-02 | 4.187E-03 |
| 7 | 50 | 3.7861E-01 | -8.6052E-01 | 1.6037E+00 | -2.7397E+00 | 4.1692E+00 | -4.7612E+00 | 3.5909E+00 | -1.562E+00 | 2.9143E-01 |
| 8 | -47.2497 | -9.2863E-02 | -2.6836E-01 | 7.5243E-01 | -1.7097E+00 | 3.1865E+00 | -4.0238E+00 | 3.1961E+00 | -1.4583E+00 | 2.8955E-01 |
| 9 | 18.4556 | -1.1227E-01 | -6.7749E-02 | 1.9183E-01 | -1.5386E-01 | 1.0492E-01 | -5.1994E-02 | 6.8558E-03 | 4.8549E-03 | -2.1088E-03 |
| 10 | 0.8788 | -7.0036E-02 | -2.065E-02 | 7.1521E-02 | -1.4071E-01 | 1.5117E-01 | -8.9937E-02 | 2.9965E-02 | -5.2165E-03 | 3.6809E-04 |
| 11 | -3.749 | -8.6321E-02 | 6.1914E-02 | -4.519E-02 | 1.0751E-02 | 7.2221E-03 | -6.3959E-03 | 2.1102E-03 | -3.4123E-04 | 2.2495E-05 |
| 12 | -2.7115 | -1.1374E-01 | 5.1748E-02 | 1.4125E-03 | -1.5256E-02 | 8.0532E-03 | -1.9686E-03 | 2.3842E-04 | -1.1259E-05 | -6.3441E-08 |
| 13 | -17.0112 | -8.8067E-02 | 3.2314E-02 | -4.5796E-03 | -1.4239E-03 | 6.2162E-04 | -7.0196E-05 | 1.9795E-06 | 2.381E-07 | 3.4104E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.1 | mm | 0.0946 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.678 for 1.68 / 19.2 the focal length is 6.099 mm and the rays meet; with the printed ones it is
  6.015 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- Rays in the inner 85 percent of the aperture meet within 2.9 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- The printed angle is the full field; half of it is given here.
