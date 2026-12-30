# Wide-angle lens, 4 elements, 2.39 mm, f/2.1

- lens: US12117669B2/table-7
- source: US12117669B2
- example: Table 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, Forbes Qcon
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.39
- f_number: 2.1
- half_field_deg: 50.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 2.39 mm at f/2.1, with a
half field of 50.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Forbes Qcon asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + u⁴ (sum of Q_m Qcon_m(u²)), with u =
  r/r_norm. Qcon_m(x) is the Jacobi polynomial P_m^(0,4)(2x - 1): Qcon_0 = 1, Qcon_1 = 6x - 5 and so
  on.

## System

- Object at a distance of 400 from surface 1.
- Stop: 0.0323 in front of surface 1.
- F-number 2.1 (focal length divided by entrance pupil diameter).
- Half field: 50.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.8000 | 0.48 | 1.55 / 56.1 | element 1, Forbes Qcon |
| 2 | -3.6744 | 0.1982 | air | Forbes Qcon |
| 3 | 1.6600 | 0.3222 | 1.67 / 20.4 | element 2, Forbes Qcon |
| 4 | 1.7088 | 0.2361 | air | Forbes Qcon |
| 5 | -11.0413 | 1.2747 | 1.55 / 56.1 | element 3, Forbes Qcon |
| 6 | -0.8390 | 0.0561 | air | Forbes Qcon |
| 7 | 1.6773 | 0.4481 | 1.64 / 23.5 | element 4, Forbes Qcon |
| 8 | 0.6358 | 0.5659 | air | Forbes Qcon |
| 9 | infinity | 0.336 | 1.52 / 64.2 | filter or cover glass |
| 10 | infinity | 0.3122 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.66 | -0.017586 | -4.1975E-04 | 1.9609E-05 | 5.6659E-06 | 1.9302E-06 | 4.4125E-06 | -1.8748E-06 | -1.0081E-06 | -2.1922E-06 |
| 2 | 0 | 6.0554 | -0.09889 | 0.0089246 | -2.1493E-04 | 2.8647E-04 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 23.93 | -0.10113 | 0.015668 | 0.0071841 | -0.0046549 | 9.4334E-04 | -5.0863E-04 | -2.86E-06 | -5.1122E-05 | 3.0072E-05 |
| 4 | 0 | 1.2355 | -0.24936 | 0.018635 | -0.0015835 | -0.0016504 | 4.729E-04 | -2.1551E-04 | -9.472E-05 | -3.7015E-05 | -1.348E-05 |
| 5 | 0 | 1.59 | 0.16528 | -0.0064237 | 0.0015711 | -3.8492E-04 | 1.2738E-04 | -2.1182E-04 | -2.868E-05 | -5.2916E-05 | -2.6042E-05 |
| 6 | 0 | 1.0112 | 0.31947 | -0.013494 | 0.028715 | 4.6173E-04 | 0.0024971 | -3.5116E-04 | 1.2519E-04 | -9.8893E-05 | 6.055E-06 |
| 7 | 0 | 1.91 | -1.1786 | 0.13524 | -0.024661 | 0.010003 | -4.4436E-04 | -6.5964E-05 | -8.1996E-04 | -3.8367E-04 | -2.3513E-04 |
| 8 | 0 | 3.3483 | -1.1947 | 0.1501 | -0.059497 | 0.018179 | -0.0088183 | -8.8666E-04 | -0.0023956 | -7.0638E-04 | -2.2697E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.39 | mm | 0.0424 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.644 for 1.64 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 2.392 mm and the rays meet; with
  the printed ones it is 2.354 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- The patent prints the letters of an ordinary power series (terms r^4, r^6 and so on), but with them
  no ray comes through. As Forbes Qcon terms, with the printed effective radius of each surface as
  normalization radius, the rays meet at the printed image plane. So the terms are read that way.
