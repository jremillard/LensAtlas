# Miniature camera lens, 9 elements, 6.84 mm

- lens: US12591111B2/example-7
- source: US12591111B2
- example: Example 7, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.84
- f_number: 1.8
- half_field_deg: 37.75
- wavelength_um: 0.555
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 9 elements and 18 aspheric surfaces. The focal length is 6.84 mm, with a half field
of 37.75 degrees.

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
- Half field: 37.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.737 | 0.913 | 1.546 / 56 | element 1, asphere |
| 2 | 12.091 | 0.065 | air | asphere |
| 3 | 11.766 | 0.295 | 1.546 / 56 | element 2, asphere |
| 4 | 15.223 | 0.059 | air | asphere |
| 5 | 9.481 | 0.242 | 1.677 / 19.2 | element 3, asphere |
| 6 | 4.748 | 0.466 | air | asphere |
| 7 | -81.868 | 0.318 | 1.546 / 56 | element 4, asphere |
| 8 | -74.556 | 0.273 | air | asphere |
| 9 | 35.458 | 0.375 | 1.667 / 20.4 | element 5, asphere |
| 10 | 16.466 | 0.582 | air | asphere |
| 11 | 9.971 | 0.499 | 1.57 / 37.4 | element 6, asphere |
| 12 | 13.773 | 0.538 | air | asphere |
| 13 | 3.651 | 0.432 | 1.546 / 56 | element 7, asphere |
| 14 | 12.801 | 0.09 | air | asphere |
| 15 | 13.9 | 0.4 | 1.57 / 37.4 | element 8, asphere |
| 16 | 16.373 | 0.765 | air | asphere |
| 17 | 6.079 | 0.494 | 1.546 / 56 | element 9, asphere |
| 18 | 2.021 | 0.37 | air | asphere |
| 19 | infinity | 0.11 | 1.518 / 64.2 |  |
| 20 | infinity | 0.793 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0266 | 3.3173E-03 | 2.5198E-02 | -1.156E-01 | 3.2606E-01 | -5.9252E-01 | 7.2839E-01 | -6.2551E-01 |
| 2 | 24.0335 | -3.782E-02 | 1.39E-01 | -4.5314E-01 | 1.0097E+00 | -1.5304E+00 | 1.6261E+00 | -1.2437E+00 |
| 3 | 24.2307 | -4.7741E-02 | 1.8031E-01 | -5.6768E-01 | 1.2463E+00 | -1.8674E+00 | 1.9463E+00 | -1.4412E+00 |
| 4 | 23.9382 | -5.6282E-02 | 2.4938E-01 | -9.0796E-01 | 2.3487E+00 | -4.2015E+00 | 5.2656E+00 | -4.7109E+00 |
| 5 | 18.8359 | -6.2015E-02 | 2.5824E-01 | -1.0726E+00 | 3.1278E+00 | -6.2312E+00 | 8.6706E+00 | -8.6083E+00 |
| 6 | 2.2992 | -1.5261E-02 | -1.8447E-02 | 2.5668E-01 | -1.2628E+00 | 3.8227E+00 | -7.7089E+00 | 1.0772E+01 |
| 7 | -81.4017 | 8.0896E-04 | -1.2826E-01 | 6.4458E-01 | -2.0819E+00 | 4.4988E+00 | -6.7486E+00 | 7.1975E+00 |
| 8 | 87.7749 | -3.3623E-02 | 1.3662E-01 | -6.8945E-01 | 2.2125E+00 | -4.791E+00 | 7.2533E+00 | -7.8451E+00 |
| 9 | 24.2949 | -5.2464E-02 | 8.6427E-02 | -3.3225E-01 | 8.9396E-01 | -1.7057E+00 | 2.3464E+00 | -2.3588E+00 |
| 10 | -10.337 | -3.7302E-02 | -1.0836E-02 | 9.5622E-02 | -2.6462E-01 | 4.3956E-01 | -4.9189E-01 | 3.8738E-01 |
| 11 | -10.337 | -3.7302E-02 | -1.0836E-02 | 9.5622E-02 | -2.6462E-01 | 4.3956E-01 | -4.9189E-01 | 3.8738E-01 |
| 12 | -90.0223 | -6.2192E-02 | 1.1929E-02 | 1.5498E-02 | -2.4386E-02 | 1.9316E-02 | -1.0061E-02 | 3.6485E-03 |
| 13 | -4.414 | -1.6385E-03 | -1.2294E-02 | 1.0435E-02 | -6.2453E-03 | 2.386E-03 | -6.1158E-04 | 1.1017E-04 |
| 14 | -30.8854 | 3.0851E-02 | -9.7328E-03 | 1.6191E-04 | 8.4752E-04 | -4.7859E-04 | 1.6363E-04 | -3.7277E-05 |
| 15 | -43.9068 | 2.3664E-02 | 1.9367E-03 | -9.0794E-03 | 5.0791E-03 | -1.6615E-03 | 3.7048E-04 | -5.9029E-05 |
| 16 | 11.7047 | 2.1258E-02 | 9.0168E-04 | -5.6102E-03 | 2.5025E-03 | -6.2122E-04 | 1.0272E-04 | -1.2068E-05 |
| 17 | 11.7047 | 2.1258E-02 | 9.0168E-04 | -5.6102E-03 | 2.5025E-03 | -6.2122E-04 | 1.0272E-04 | -1.2068E-05 |
| 18 | -6.9742 | -4.573E-02 | 1.6097E-02 | -4.7436E-03 | 1.0861E-03 | -1.9125E-04 | 2.4908E-05 | -2.2689E-06 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 3.8219E-01 | -1.6713E-01 | 5.1932E-02 | -1.1197E-02 | 1.5923E-03 | -1.3431E-04 | 5.0894E-06 |
| 2 | 6.9569E-01 | -2.8575E-01 | 8.5405E-02 | -1.8096E-02 | 2.5779E-03 | -2.2155E-04 | 8.6822E-06 |
| 3 | 7.6793E-01 | -2.949E-01 | 8.0646E-02 | -1.5245E-02 | 1.8791E-03 | -1.3436E-04 | 4.1526E-06 |
| 4 | 3.0461E+00 | -1.4271E+00 | 4.7971E-01 | -1.127E-01 | 1.7555E-02 | -1.6269E-03 | 6.7814E-05 |
| 5 | 6.1754E+00 | -3.2083E+00 | 1.1952E+00 | -3.1104E-01 | 5.3653E-02 | -5.5077E-03 | 2.5448E-04 |
| 6 | -1.0651E+01 | 7.5069E+00 | -3.7479E+00 | 1.2951E+00 | -2.9462E-01 | 3.9689E-02 | -2.3987E-03 |
| 7 | -5.5228E+00 | 3.0512E+00 | -1.1998E+00 | 3.2658E-01 | -5.8253E-02 | 6.094E-03 | -2.814E-04 |
| 8 | 6.1316E+00 | -3.4678E+00 | 1.4048E+00 | -3.9723E-01 | 7.4419E-02 | -8.2984E-03 | 4.1682E-04 |
| 9 | 1.7438E+00 | -9.4537E-01 | 3.7069E-01 | -1.0212E-01 | 1.8714E-02 | -2.0447E-03 | 1.0063E-04 |
| 10 | -2.1882E-01 | 8.9046E-02 | -2.5877E-02 | 5.237E-03 | -7.0104E-04 | 5.5792E-05 | -1.999E-06 |
| 11 | -2.1882E-01 | 8.9046E-02 | -2.5877E-02 | 5.237E-03 | -7.0104E-04 | 5.5792E-05 | -1.999E-06 |
| 12 | -9.3619E-04 | 1.7023E-04 | -2.1729E-05 | 1.9006E-06 | -1.0837E-07 | 3.627E-09 | -5.4031E-11 |
| 13 | -1.4269E-05 | 1.3351E-06 | -8.9363E-08 | 4.1667E-09 | -1.284E-10 | 2.3483E-12 | -1.929E-14 |
| 14 | 5.82E-06 | -6.3259E-07 | 4.7922E-08 | -2.4852E-09 | 8.4198E-11 | -1.6801E-12 | 1.4978E-14 |
| 15 | 6.8511E-06 | -5.8229E-07 | 3.5953E-08 | -1.5729E-09 | 4.6272E-11 | -8.2119E-13 | 6.6401E-15 |
| 16 | 1.0486E-06 | -6.9949E-08 | 3.6942E-09 | -1.5393E-10 | 4.7316E-12 | -9.2578E-14 | 8.3947E-16 |
| 17 | 1.0486E-06 | -6.9949E-08 | 3.6942E-09 | -1.5393E-10 | 4.7316E-12 | -9.2578E-14 | 8.3947E-16 |
| 18 | 1.3347E-07 | -4.0838E-09 | -2.4251E-11 | 7.6176E-12 | -3.0427E-13 | 5.5689E-15 | -4.0883E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.84 | mm | 0.0274 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.262 | mm | 0.0501 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 92.074 | mm | 0.737 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.344 | mm | 0.115 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1505.037 | mm | 12 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -46.461 | mm | 0.372 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 60.447 | mm | 0.484 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 9.198 | mm | 0.0736 | printed | TABLE-US-00019 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 152.439 | mm | 1.22 | printed | TABLE-US-00019 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -5.791 | mm | 0.0463 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants, aspheric terms.
- The printed F-number is 1.8, but the aspheric coefficients, printed to 5 digits up to the 30th
  order, lose all accuracy beyond about 1.6 mm from the axis, so the full aperture and the outermost
  field cannot be traced; a smaller aperture is used. Some neighbouring conic constants are printed
  identical; kept as printed.
- Aperture: the text prints this F-number.
- Index: the patent does not say for which light it is. 3 of the 5 materials are known glasses and
  plastics that have this index at 555 nm (green), none at the d line: 1.518 is the glass with
  1.51680 at the d line.
