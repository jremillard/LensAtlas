# Wide-angle lens, 10 elements, 1.892 mm, f/3.6

- lens: US10067314B2/table-7
- source: US10067314B2
- example: Table 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, freeform XY polynomial
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.892
- f_number: 3.6
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Lens
system and camera system including the lens system". It has 10 elements and 4 freeform surfaces. The
focal length is 1.892 mm at f/3.6, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Freeform surface: z = c r² / (1 + sqrt(1 - c² r²)) + the sum of the coefficients times x^m y^n,
  with r² = x² + y² and x, y in mm. x runs along the long side of the image.

## System

- Object at infinity.
- Stop: surface 7.
- F-number 3.6 (focal length divided by entrance pupil diameter).
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.743 | 2.3 | 1.83518 / 37.9 | element 1 |
| 2 | 14.530 | 6.179 | air |  |
| 3 | 65.801 | 1.1 | 1.72500 / 54.0 | element 2 |
| 4 | 10.625 | 6.819 | air |  |
| 5 | -20.666 | 12 | 1.68134 / 41.9 | element 3, freeform |
| 6 | -19.515 | 12.336 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 68.740 | 1.184 | 1.77739 / 44.3 | element 4, freeform |
| 9 | -21.805 | 2.625 | air |  |
| 10 | -12.865 | 0.8 | 1.72500 / 54.0 | element 5 |
| 11 | 8.592 | 4.325 | 1.50089 / 59.8 | element 6 |
| 12 | -23.150 | 0.15 | air |  |
| 13 | 27.706 | 5.168 | 1.53840 / 66.9 | element 7 |
| 14 | -9.671 | 0.15 | air |  |
| 15 | -11.459 | 0.8 | 1.84996 / 24.1 | element 8 |
| 16 | 20.399 | 0.84 | air |  |
| 17 | 53.417 | 4.187 | 1.61976 / 63.0 | element 9 |
| 18 | -11.520 | 0.15 | air |  |
| 19 | 15.914 | 6.907 | 1.74075 / 50.5 | element 10, freeform |
| 20 | -11.308 | 5.319 | air | freeform |
| 21 | infinity | 1 | 1.51680 / 64.2 | filter or cover glass |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| term | surface 5 | surface 8 | surface 19 | surface 20 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 7.89476E-03 | 2E-02 | -6.79037E-03 | 4.16639E-02 |
| x^0 y^2 | 3.7153E-03 | 1.91798E-02 | 8.45244E-03 | 7.15474E-02 |
| x^4 y^0 | 2.99988E-05 | 0 | 3.45044E-06 | 2.58097E-04 |
| x^2 y^2 | 1.37401E-04 | 0 | 1.97528E-04 | 1.17738E-03 |
| x^0 y^4 | -7.97496E-05 | 0 | -3.38603E-05 | -1.25485E-04 |
| x^6 y^0 | -2.90221E-07 | 0 | 3.77071E-07 | 1.9301E-06 |
| x^4 y^2 | -1.09811E-06 | 0 | 4.27062E-06 | 1.31712E-05 |
| x^2 y^4 | -1.40442E-06 | 0 | 2.20075E-06 | 1.13855E-05 |
| x^0 y^6 | -8.33367E-07 | 0 | -6.16069E-07 | -4.71216E-06 |
| x^8 y^0 | 0 | 0 | -3.47413E-09 | -1.5161E-08 |
| x^6 y^2 | 0 | 0 | -5.44191E-08 | -1.3367E-08 |
| x^4 y^4 | 0 | 0 | -7.26313E-08 | -2.18584E-08 |
| x^2 y^6 | 0 | 0 | 7.5363E-08 | 3.52717E-07 |
| x^0 y^8 | 0 | 0 | -4.18877E-09 | 4.4625E-08 |
| x^8 y^2 | 0 | 0 | 3.55566E-10 | 0 |
| x^6 y^4 | 0 | 0 | 4.57517E-10 | 0 |
| x^4 y^6 | 0 | 0 | -9.12121E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.892 | mm | 0.0121 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the terms C1 to C66 of the freeform surfaces. Term C_j belongs to x^m y^n with j
  = ((m+n)² + m + 3n)/2 + 1. Ray tracing confirms this: with the terms, rays through 3 mm of the
  stop meet within 8 micrometers from 0 to 60 degrees along both axes, without them they miss each
  other by up to 1500.
- The printed focal length `f` of 1.892 mm is that of the spheres alone, without the freeform terms.
  With the terms the focal length near the axis is 4.55 mm in x and 4.48 mm in y.
- The image is a rectangle: 8.652 mm to the side, 6.489 mm up and 10.815 mm to the corner. The half
  field is that of the corner.
