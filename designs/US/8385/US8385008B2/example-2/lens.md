# Wide-angle lens, 7 elements, 0.89 mm, f/2.05

- lens: US8385008B2/example-2
- source: US8385008B2
- example: Example 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.89
- f_number: 2.05
- half_field_deg: 60.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Optical lens system with a wide
field of view". It has 7 elements and 10 aspheric surfaces. The focal length is 0.89 mm at f/2.05,
with a half field of 60.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Half field: 60.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.8242 | 0.8 | 1.804 / 46.5 | element 1 |
| 2 | 2.9164 | 2.02 | air |  |
| 3 | 26.4861 | 0.8 | 1.729 / 54.5 | element 2 |
| 4 | 2.7935 | 0.9 | air |  |
| 5 | -6.90340 | 1.94 | 1.632 / 23.4 | element 3, asphere |
| 6 | -3.56470 | 0.419 | air | asphere |
| 7 | -4.03370 | 2 | 1.544 / 55.9 | element 4, asphere |
| 8 | -3.17980 | 2.079 | air | asphere |
| 9 | infinity | 0.1 | air | stop |
| 10 | 2.08950 | 0.771 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.50586 | 0.1 | air | asphere |
| 12 | -2.07789 | 0.45 | 1.632 / 23.4 | element 6, asphere |
| 13 | 4.19640 | 0.1 | air | asphere |
| 14 | 15.24220 | 0.479 | 1.544 / 55.9 | element 7, asphere |
| 15 | -3.62830 | 0.5 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.4 | 1.517 / 64.2 | filter or cover glass |
| 19 | infinity | 0.316 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -50 | 1.89598E-02 | -6.76222E-04 | -2.63523E-05 | 3.17227E-05 |
| 6 | -10.0864 | 2.51495E-04 | 3.31961E-03 | -1.05598E-03 | 1.96781E-04 |
| 7 | 0.750423 | 1.69123E-03 | 2.71617E-03 | -3.00081E-04 | 1.06273E-04 |
| 8 | -0.524959 | 1.73493E-03 | 2.89335E-03 | -8.40675E-04 | 1.19946E-04 |
| 10 | 0.0929473 | 1.97014E-02 | -4.06788E-02 | 1.00646E-01 | -2.24553E-01 |
| 11 | -1.65332 | 1.67417E-01 | -2.65303E-01 | -3.25895E-02 | 4.34582E-02 |
| 12 | -15.3641 | -1.93452E-01 | 1.11435E-01 | -2.2106E-01 | 2.13943E-01 |
| 13 | 2.33459 | -1.23876E-01 | 1.40265E-01 | 7.38231E-02 | -7.25735E-02 |
| 14 | 49.3451 | 3.12734E-01 | 5.58464E-03 | -6.06858E-02 | 2.42413E-02 |
| 15 | -4.343 | 3.28044E-01 | 1.37213E-01 | -7.51222E-02 | 1.09873E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.89 | mm | 0.0115 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
