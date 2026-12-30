# Miniature camera lens, 9 elements, 6.892 mm

- lens: US12591111B2/example-5
- source: US12591111B2
- example: Example 5, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.892
- f_number: 1.81
- half_field_deg: 37.55
- wavelength_um: 0.555
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 9 elements and 18 aspheric surfaces. The focal length is 6.892 mm, with a half field
of 37.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm (green), see the notes. The Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.733 | 0.93 | 1.546 / 56 | element 1, asphere |
| 2 | 12.395 | 0.066 | air | asphere |
| 3 | 12.018 | 0.28 | 1.546 / 56 | element 2, asphere |
| 4 | 14.454 | 0.053 | air | asphere |
| 5 | 9.129 | 0.26 | 1.687 / 18.4 | element 3, asphere |
| 6 | 4.769 | 0.467 | air | asphere |
| 7 | -54.759 | 0.333 | 1.546 / 56 | element 4, asphere |
| 8 | -53.114 | 0.276 | air | asphere |
| 9 | 58.921 | 0.4 | 1.667 / 20.4 | element 5, asphere |
| 10 | 21.238 | 0.589 | air | asphere |
| 11 | 11.22 | 0.493 | 1.57 / 37.4 | element 6, asphere |
| 12 | 15.372 | 0.516 | air | asphere |
| 13 | 3.613 | 0.446 | 1.546 / 56 | element 7, asphere |
| 14 | 13.295 | 0.09 | air | asphere |
| 15 | 17 | 0.38 | 1.57 / 37.4 | element 8, asphere |
| 16 | 16.313 | 0.766 | air | asphere |
| 17 | 6.03 | 0.501 | 1.546 / 56 | element 9, asphere |
| 18 | 2.031 | 0.37 | air | asphere |
| 19 | infinity | 0.11 | 1.518 / 64.2 |  |
| 20 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0325 | 2.23E-03 | 3.0549E-02 | -1.2573E-01 | 3.2605E-01 | -5.5696E-01 | 6.5353E-01 | -5.4129E-01 |
| 2 | 24.3947 | -3.4135E-02 | 1.1122E-01 | -3.5016E-01 | 7.8027E-01 | -1.2034E+00 | 1.3193E+00 | -1.0535E+00 |
| 3 | 24.2626 | -4.607E-02 | 1.7099E-01 | -5.5149E-01 | 1.2721E+00 | -2.0445E+00 | 2.3326E+00 | -1.9271E+00 |
| 4 | 25.185 | -5.7811E-02 | 2.4464E-01 | -8.388E-01 | 2.111E+00 | -3.7901E+00 | 4.8662E+00 | -4.517E+00 |
| 5 | 18.9501 | -6.4938E-02 | 2.7175E-01 | -1.1009E+00 | 3.2168E+00 | -6.5718E+00 | 9.5075E+00 | -9.8906E+00 |
| 6 | 2.3038 | -1.9434E-02 | 2.8396E-02 | -4.283E-02 | -4.2112E-02 | 5.4412E-01 | -1.7135E+00 | 3.1159E+00 |
| 7 | 94.9813 | 1.2524E-02 | -2.5625E-01 | 1.3553E+00 | -4.569E+00 | 1.0399E+01 | -1.6585E+01 | 1.8962E+01 |
| 8 | 24.4712 | -2.4046E-02 | 4.5331E-02 | -2.7933E-01 | 1.0574E+00 | -2.5593E+00 | 4.182E+00 | -4.7772E+00 |
| 9 | 1.6345 | -5.2085E-02 | 7.4109E-02 | -2.6809E-01 | 6.9128E-01 | -1.2584E+00 | 1.6471E+00 | -1.5795E+00 |
| 10 | -5.5726 | -4.0243E-02 | 6.6385E-03 | 3.4328E-02 | -1.2836E-01 | 2.3915E-01 | -2.882E-01 | 2.403E-01 |
| 11 | -31.7127 | -4.2807E-02 | 1.8965E-02 | -2.2576E-03 | -6.9689E-03 | 7.9937E-03 | -5.1646E-03 | 2.3074E-03 |
| 12 | -81.9689 | -6.3118E-02 | 1.3843E-02 | 1.2763E-02 | -2.1571E-02 | 1.7401E-02 | -9.1851E-03 | 3.3712E-03 |
| 13 | -4.4171 | -1.2227E-03 | -1.355E-02 | 1.1748E-02 | -6.995E-03 | 2.6562E-03 | -6.7782E-04 | 1.2165E-04 |
| 14 | -29.8505 | 3.285E-02 | -1.2847E-02 | 2.9903E-03 | -7.6597E-04 | 1.1421E-04 | 1.7229E-05 | -1.2182E-05 |
| 15 | -36.3656 | 2.2232E-02 | 4.0171E-03 | -1.0498E-02 | 5.6294E-03 | -1.7926E-03 | 3.9028E-04 | -6.0922E-05 |
| 16 | 11.9405 | 1.8544E-02 | 4.5859E-03 | -8.2105E-03 | 3.6185E-03 | -9.2803E-04 | 1.589E-04 | -1.9035E-05 |
| 17 | -72.7544 | -6.7022E-02 | 2.149E-02 | -3.3579E-03 | -2.5014E-04 | 2.5597E-04 | -6.1592E-05 | 8.5092E-06 |
| 18 | -6.9289 | -4.6181E-02 | 1.6261E-02 | -4.6436E-03 | 9.83E-04 | -1.5069E-04 | 1.536E-05 | -7.7197E-07 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 3.2128E-01 | -1.3718E-01 | 4.1782E-02 | -8.8554E-03 | 1.2408E-03 | -1.0331E-04 | 3.8703E-06 |
| 2 | 6.2085E-01 | -2.7036E-01 | 8.5941E-02 | -1.9378E-02 | 2.9331E-03 | -2.6699E-04 | 1.1034E-05 |
| 3 | 1.166E+00 | -5.1703E-01 | 1.6605E-01 | -3.7571E-02 | 5.6752E-03 | -5.1338E-04 | 2.1023E-05 |
| 4 | 3.0543E+00 | -1.5037E+00 | 5.3284E-01 | -1.3228E-01 | 2.1815E-02 | -2.1452E-03 | 9.5115E-05 |
| 5 | 7.4676E+00 | -4.0936E+00 | 1.6117E+00 | -4.4379E-01 | 8.1092E-02 | -8.8294E-03 | 4.3338E-04 |
| 6 | -3.7199E+00 | 3.0408E+00 | -1.7173E+00 | 6.5994E-01 | -1.649E-01 | 2.4171E-02 | -1.5778E-03 |
| 7 | -1.5715E+01 | 9.4481E+00 | -4.0756E+00 | 1.2283E+00 | -2.4531E-01 | 2.915E-02 | -1.5588E-03 |
| 8 | 3.8899E+00 | -2.2719E+00 | 9.4504E-01 | -2.7336E-01 | 5.2268E-02 | -5.94E-03 | 3.0384E-04 |
| 9 | 1.121E+00 | -5.8872E-01 | 2.2581E-01 | -6.1431E-02 | 1.1211E-02 | -1.2285E-03 | 6.0961E-05 |
| 10 | -1.4233E-01 | 6.0363E-02 | -1.8205E-02 | 3.8129E-03 | -5.2717E-04 | 4.3272E-05 | -1.5975E-06 |
| 11 | -7.4495E-04 | 1.7552E-04 | -3.0008E-05 | 3.6301E-06 | -2.9391E-07 | 1.4216E-08 | -3.089E-10 |
| 12 | -8.7419E-04 | 1.6035E-04 | -2.0613E-05 | 1.8131E-06 | -1.0384E-07 | 3.4869E-09 | -5.2076E-11 |
| 13 | -1.5701E-05 | 1.4642E-06 | -9.77E-08 | 4.5422E-09 | -1.3959E-10 | 2.5468E-12 | -2.0873E-14 |
| 14 | 2.7824E-06 | -3.7221E-07 | 3.2305E-08 | -1.8501E-09 | 6.7749E-11 | -1.4412E-12 | 1.3567E-14 |
| 15 | 6.9617E-06 | -5.8612E-07 | 3.6086E-08 | -1.5841E-09 | 4.7003E-11 | -8.4442E-13 | 6.9264E-15 |
| 16 | 1.6249E-06 | -9.9364E-08 | 4.3366E-09 | -1.3348E-10 | 2.8221E-12 | -3.8191E-14 | 2.5863E-16 |
| 17 | -7.7092E-07 | 4.7836E-08 | -2.052E-09 | 5.9929E-11 | -1.1383E-12 | 1.2684E-14 | -6.2923E-17 |
| 18 | -2.8932E-08 | 8.2719E-09 | -6.8138E-10 | 3.1542E-11 | -8.7237E-13 | 1.3496E-14 | -9.0175E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.892 | mm | 0.0276 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.209 | mm | 0.0497 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 125.456 | mm | 1 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.898 | mm | 0.119 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3022.289 | mm | 24.2 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -50.003 | mm | 0.4 | printed | TABLE-US-00013 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 69.83 | mm | 0.559 | printed | TABLE-US-00013 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 8.938 | mm | 0.0715 | printed | TABLE-US-00013 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -886.026 | mm | 7.09 | printed | TABLE-US-00013 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -5.865 | mm | 0.0469 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants, aspheric terms.
- The printed F-number is 1.81, but the aspheric coefficients, printed to 5 digits up to the 30th
  order, lose all accuracy beyond about 1.6 mm from the axis, so the full aperture and the outermost
  field cannot be traced; a smaller aperture is used.
- Aperture: the text prints this F-number.
- Index: the patent does not say for which light it is. 3 of the 5 materials are known glasses and
  plastics that have this index at 555 nm (green), none at the d line: 1.518 is the glass with
  1.51680 at the d line.
