# Miniature camera lens, 9 elements, 6.85 mm

- lens: US12591111B2/example-3
- source: US12591111B2
- example: Example 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.85
- f_number: not given
- half_field_deg: 37.75
- wavelength_um: 0.555
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 9 elements and 18 aspheric surfaces. The focal length is 6.85 mm, with a half field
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
- F-number: 1.81 is printed, but use F/4, see the notes. No expected value depends on it.
- Half field: 37.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.738 | 0.906 | 1.546 / 56 | element 1, asphere |
| 2 | 12.118 | 0.067 | air | asphere |
| 3 | 11.796 | 0.293 | 1.546 / 56 | element 2, asphere |
| 4 | 15.276 | 0.062 | air | asphere |
| 5 | 9.511 | 0.242 | 1.677 / 19.2 | element 3, asphere |
| 6 | 4.756 | 0.466 | air | asphere |
| 7 | -80 | 0.318 | 1.546 / 56 | element 4, asphere |
| 8 | -82.565 | 0.272 | air | asphere |
| 9 | 33.797 | 0.377 | 1.667 / 20.4 | element 5, asphere |
| 10 | 16.284 | 0.584 | air | asphere |
| 11 | 9.85 | 0.495 | 1.57 / 37.4 | element 6, asphere |
| 12 | 13.607 | 0.541 | air | asphere |
| 13 | 3.649 | 0.429 | 1.546 / 56 | element 7, asphere |
| 14 | 15.376 | 0.091 | air | asphere |
| 15 | 17 | 0.401 | 1.57 / 37.4 | element 8, asphere |
| 16 | 16.398 | 0.764 | air | asphere |
| 17 | 6.093 | 0.493 | 1.546 / 56 | element 9, asphere |
| 18 | 2.024 | 0.37 | air | asphere |
| 19 | infinity | 0.11 | 1.518 / 64.2 |  |
| 20 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0261 | 3.5273E-03 | 2.3556E-02 | -1.0911E-01 | 3.1064E-01 | -5.69E-01 | 7.0449E-01 | -6.0902E-01 |
| 2 | 24.0358 | -3.7352E-02 | 1.3499E-01 | -4.3648E-01 | 9.6566E-01 | -1.4482E+00 | 1.5151E+00 | -1.1349E+00 |
| 3 | 24.2696 | -4.737E-02 | 1.7674E-01 | -5.5509E-01 | 1.2197E+00 | -1.825E+00 | 1.891E+00 | -1.3843E+00 |
| 4 | 23.7867 | -5.6639E-02 | 2.5554E-01 | -9.5008E-01 | 2.5036E+00 | -4.5536E+00 | 5.7983E+00 | -5.2706E+00 |
| 5 | 18.814 | -6.2053E-02 | 2.6127E-01 | -1.0931E+00 | 3.1961E+00 | -6.3725E+00 | 8.8685E+00 | -8.8039E+00 |
| 6 | 2.2937 | -1.5064E-02 | -2.2176E-02 | 2.9211E-01 | -1.4474E+00 | 4.409E+00 | -8.9317E+00 | 1.2525E+01 |
| 7 | -94.9333 | -6.4041E-04 | -1.1848E-01 | 6.1908E-01 | -2.0863E+00 | 4.7123E+00 | -7.4076E+00 | 8.306E+00 |
| 8 | 94.9207 | -3.3003E-02 | 1.305E-01 | -6.5755E-01 | 2.1115E+00 | -4.5779E+00 | 6.9373E+00 | -7.5064E+00 |
| 9 | 25.1367 | -5.0286E-02 | 6.7929E-02 | -2.4983E-01 | 6.6171E-01 | -1.2617E+00 | 1.7477E+00 | -1.7765E+00 |
| 10 | -10.4559 | -3.6111E-02 | -1.99E-02 | 1.2951E-01 | -3.4274E-01 | 5.6026E-01 | -6.2266E-01 | 4.8921E-01 |
| 11 | -28.0517 | -4.2917E-02 | 1.8066E-02 | -1.078E-03 | -6.1903E-03 | 5.1227E-03 | -2.2023E-03 | 5.7315E-04 |
| 12 | -90.426 | -6.1731E-02 | 1.0382E-02 | 1.7225E-02 | -2.5116E-02 | 1.9175E-02 | -9.7561E-03 | 3.4881E-03 |
| 13 | -4.484 | -3.9789E-04 | -1.5356E-02 | 1.3532E-02 | -8.0102E-03 | 3.0265E-03 | -7.6927E-04 | 1.3745E-04 |
| 14 | -4.484 | -3.9789E-04 | -1.5356E-02 | 1.3532E-02 | -8.0102E-03 | 3.0265E-03 | -7.6927E-04 | 1.3745E-04 |
| 15 | -43.8087 | 2.462E-02 | 7.5862E-05 | -7.4388E-03 | 4.2588E-03 | -1.4035E-03 | 3.1629E-04 | -5.1172E-05 |
| 16 | 11.8383 | 2.2025E-02 | 1.4561E-04 | -5.3103E-03 | 2.4698E-03 | -6.4007E-04 | 1.1225E-04 | -1.4269E-05 |
| 17 | -84.4472 | -6.4438E-02 | 1.8902E-02 | -2.1174E-03 | -5.8896E-04 | 3.1123E-04 | -6.6722E-05 | 8.6788E-06 |
| 18 | -7.0202 | -4.6207E-02 | 1.6573E-02 | -5.0721E-03 | 1.2336E-03 | -2.3537E-04 | 3.3886E-05 | -3.5345E-06 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 3.7446E-01 | -1.6474E-01 | 5.1487E-02 | -1.1163E-02 | 1.5961E-03 | -1.3535E-04 | 5.155E-06 |
| 2 | 6.1873E-01 | -2.4671E-01 | 7.1389E-02 | -1.4626E-02 | 2.0155E-03 | -1.6786E-04 | 6.395E-06 |
| 3 | 7.2429E-01 | -2.7085E-01 | 7.1339E-02 | -1.2785E-02 | 1.457E-03 | -9.1984E-05 | 2.2641E-06 |
| 4 | 3.4637E+00 | -1.6498E+00 | 5.6408E-01 | -1.3485E-01 | 2.1385E-02 | -2.0192E-03 | 8.5837E-05 |
| 5 | 6.3151E+00 | -3.2806E+00 | 1.2221E+00 | -3.1807E-01 | 5.4875E-02 | -5.6344E-03 | 2.6042E-04 |
| 6 | -1.2422E+01 | 8.7794E+00 | -4.395E+00 | 1.5227E+00 | -3.4727E-01 | 4.6898E-02 | -2.8413E-03 |
| 7 | -6.7271E+00 | 3.9413E+00 | -1.653E+00 | 4.8338E-01 | -9.3497E-02 | 1.0738E-02 | -5.537E-04 |
| 8 | 5.8661E+00 | -3.3157E+00 | 1.342E+00 | -3.79E-01 | 7.0906E-02 | -7.895E-03 | 3.9595E-04 |
| 9 | 1.3311E+00 | -7.3228E-01 | 2.9144E-01 | -8.1454E-02 | 1.5131E-02 | -1.674E-03 | 8.333E-05 |
| 10 | -2.7647E-01 | 1.1278E-01 | -3.2899E-02 | 6.6904E-03 | -9.0064E-04 | 7.2116E-05 | -2.6002E-06 |
| 11 | -8.62E-05 | 5.3489E-06 | 2.3671E-07 | -1.6017E-08 | -8.9E-09 | 1.1825E-09 | -4.4183E-11 |
| 12 | -8.8802E-04 | 1.6083E-04 | -2.0496E-05 | 1.7921E-06 | -1.0222E-07 | 3.4237E-09 | -5.1052E-11 |
| 13 | -1.7642E-05 | 1.6349E-06 | -1.0835E-07 | 5.0022E-09 | -1.5268E-10 | 2.7673E-12 | -2.254E-14 |
| 14 | -1.7642E-05 | 1.6349E-06 | -1.0835E-07 | 5.0022E-09 | -1.5268E-10 | 2.7673E-12 | -2.254E-14 |
| 15 | 6.0524E-06 | -5.2536E-07 | 3.3158E-08 | -1.4823E-09 | 4.4491E-11 | -8.0387E-13 | 6.6008E-15 |
| 16 | 1.366E-06 | -1.0088E-07 | 5.7762E-09 | -2.4984E-10 | 7.6286E-12 | -1.4441E-13 | 1.2564E-15 |
| 17 | -7.5193E-07 | 4.4832E-08 | -1.8479E-09 | 5.1705E-11 | -9.3594E-13 | 9.8614E-15 | -4.5759E-17 |
| 18 | 2.5879E-07 | -1.2844E-08 | 4.0534E-10 | -6.8373E-12 | 1.3529E-14 | 1.4568E-15 | -1.7133E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.85 | mm | 0.0274 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.262 | mm | 0.0501 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 92.063 | mm | 0.737 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.349 | mm | 0.115 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4930.697 | mm | 39.4 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -47.527 | mm | 0.38 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 59.682 | mm | 0.477 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 8.648 | mm | 0.0692 | printed | TABLE-US-00007 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -1071.936 | mm | 8.58 | printed | TABLE-US-00007 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -5.796 | mm | 0.0464 | printed | TABLE-US-00007 or the text next to it |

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
  field cannot be traced; a smaller aperture is used. The patent prints K=-4.484 for both S13 and
  S14; kept as printed.
- Index: the patent does not say for which light it is. 3 of the 5 materials are known glasses and
  plastics that have this index at 555 nm (green), none at the d line: 1.518 is the glass with
  1.51680 at the d line.
