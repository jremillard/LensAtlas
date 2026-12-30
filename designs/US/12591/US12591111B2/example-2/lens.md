# Miniature camera lens, 9 elements, 6.779 mm

- lens: US12591111B2/example-2
- source: US12591111B2
- example: Example 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.779
- f_number: 1.79
- half_field_deg: 38
- wavelength_um: 0.555
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 9 elements and 18 aspheric surfaces. The focal length is 6.779 mm, with a half field
of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.736 | 0.913 | 1.546 / 56 | element 1, asphere |
| 2 | 12.06 | 0.065 | air | asphere |
| 3 | 11.75 | 0.296 | 1.546 / 56 | element 2, asphere |
| 4 | 15.278 | 0.062 | air | asphere |
| 5 | 9.526 | 0.24 | 1.677 / 19.2 | element 3, asphere |
| 6 | 4.734 | 0.46 | air | asphere |
| 7 | -108.003 | 0.309 | 1.546 / 56 | element 4, asphere |
| 8 | -82.587 | 0.271 | air | asphere |
| 9 | 32.856 | 0.375 | 1.667 / 20.4 | element 5, asphere |
| 10 | 15.616 | 0.569 | air | asphere |
| 11 | 9.574 | 0.498 | 1.57 / 37.4 | element 6, asphere |
| 12 | 13.603 | 0.552 | air | asphere |
| 13 | 3.677 | 0.42 | 1.546 / 56 | element 7, asphere |
| 14 | 19.242 | 0.09 | air | asphere |
| 15 | 19.402 | 0.401 | 1.57 / 37.4 | element 8, asphere |
| 16 | 16.481 | 0.75 | air | asphere |
| 17 | 6.114 | 0.49 | 1.546 / 56 | element 9, asphere |
| 18 | 2.013 | 0.37 | air | asphere |
| 19 | infinity | 0.11 | 1.518 / 64.2 |  |
| 20 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0245 | 5.1057E-03 | 1.1882E-02 | -6.2696E-02 | 1.9624E-01 | -3.8023E-01 | 4.8634E-01 | -4.2788E-01 |
| 2 | 24.0134 | -3.9804E-02 | 1.5784E-01 | -5.3065E-01 | 1.193E+00 | -1.8089E+00 | 1.9159E+00 | -1.4581E+00 |
| 3 | 24.2773 | -4.9683E-02 | 1.9988E-01 | -6.5238E-01 | 1.4531E+00 | -2.1903E+00 | 2.2941E+00 | -1.7122E+00 |
| 4 | 23.5813 | -5.6893E-02 | 2.6147E-01 | -9.6941E-01 | 2.5003E+00 | -4.4116E+00 | 5.4266E+00 | -4.7547E+00 |
| 5 | 18.7707 | -6.148E-02 | 2.559E-01 | -1.0563E+00 | 3.0386E+00 | -5.9512E+00 | 8.13E+00 | -7.9216E+00 |
| 6 | 2.2857 | -1.4052E-02 | -3.4821E-02 | 3.7165E-01 | -1.7536E+00 | 5.183E+00 | -1.0261E+01 | 1.4108E+01 |
| 7 | -94.0701 | -3.3074E-03 | -8.4683E-02 | 4.0123E-01 | -1.2199E+00 | 2.4293E+00 | -3.2654E+00 | 3.0069E+00 |
| 8 | 94.7821 | -3.6137E-02 | 1.6255E-01 | -8.1721E-01 | 2.6167E+00 | -5.6741E+00 | 8.6222E+00 | -9.3708E+00 |
| 9 | 26.7287 | -5.5841E-02 | 1.1686E-01 | -4.7165E-01 | 1.3034E+00 | -2.5302E+00 | 3.5198E+00 | -3.5594E+00 |
| 10 | -10.3246 | -3.8704E-02 | -1.3043E-03 | 6.2322E-02 | -1.8922E-01 | 3.2205E-01 | -3.6275E-01 | 2.8586E-01 |
| 11 | -26.8951 | -4.4171E-02 | 2.3813E-02 | -1.3914E-02 | 1.0949E-02 | -9.8822E-03 | 6.8507E-03 | -3.2915E-03 |
| 12 | -94.9971 | -6.2255E-02 | 1.3104E-02 | 1.1811E-02 | -1.9329E-02 | 1.5187E-02 | -7.8482E-03 | 2.8371E-03 |
| 13 | -4.5669 | -3.2257E-03 | -8.4083E-03 | 6.4599E-03 | -4.0922E-03 | 1.6555E-03 | -4.4343E-04 | 8.2856E-05 |
| 14 | -26.6451 | 2.8825E-02 | -6.911E-03 | -1.3811E-03 | 1.1203E-03 | -3.8357E-04 | 9.7548E-05 | -1.919E-05 |
| 15 | -44.4683 | 2.5617E-02 | -2.6692E-03 | -4.6629E-03 | 2.7361E-03 | -8.7797E-04 | 1.9382E-04 | -3.1149E-05 |
| 16 | 11.6714 | 2.4347E-02 | -3.3064E-03 | -2.8769E-03 | 1.502E-03 | -4.084E-04 | 7.866E-05 | -1.1696E-05 |
| 17 | -86.9396 | -6.1728E-02 | 1.6583E-02 | -9.7047E-04 | -9.284E-04 | 3.731E-04 | -7.3779E-05 | 9.1633E-06 |
| 18 | -7.0478 | -4.3662E-02 | 1.4745E-02 | -4.3045E-03 | 1.0467E-03 | -2.1133E-04 | 3.3425E-05 | -3.9225E-06 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 2.6511E-01 | -1.1674E-01 | 3.6346E-02 | -7.8239E-03 | 1.1081E-03 | -9.291E-05 | 3.4951E-06 |
| 2 | 8.1085E-01 | -3.31E-01 | 9.8299E-02 | -2.0692E-02 | 2.9277E-03 | -2.4976E-04 | 9.7075E-06 |
| 3 | 9.2548E-01 | -3.6411E-01 | 1.0345E-01 | -2.0703E-02 | 2.7716E-03 | -2.2294E-04 | 8.1533E-06 |
| 4 | 3.0089E+00 | -1.3799E+00 | 4.5457E-01 | -1.0484E-01 | 1.6067E-02 | -1.469E-03 | 6.0596E-05 |
| 5 | 5.5786E+00 | -2.8468E+00 | 1.0426E+00 | -2.6701E-01 | 4.5377E-02 | -4.5942E-03 | 2.096E-04 |
| 6 | -1.3737E+01 | 9.5367E+00 | -4.6903E+00 | 1.5966E+00 | -3.5774E-01 | 4.7468E-02 | -2.8257E-03 |
| 7 | -1.8848E+00 | 7.7224E-01 | -1.8102E-01 | 1.0031E-02 | 6.6241E-03 | -1.7843E-03 | 1.4758E-04 |
| 8 | 7.3617E+00 | -4.1842E+00 | 1.7027E+00 | -4.8328E-01 | 9.082E-02 | -1.015E-02 | 5.1056E-04 |
| 9 | 2.6344E+00 | -1.424E+00 | 5.549E-01 | -1.5154E-01 | 2.7483E-02 | -2.9689E-03 | 1.444E-04 |
| 10 | -1.613E-01 | 6.5554E-02 | -1.9035E-02 | 3.852E-03 | -5.1604E-04 | 4.1137E-05 | -1.4778E-06 |
| 11 | 1.0958E-03 | -2.5419E-04 | 4.0761E-05 | -4.4045E-06 | 3.0425E-07 | -1.2055E-08 | 2.0687E-10 |
| 12 | -7.2846E-04 | 1.3281E-04 | -1.7012E-05 | 1.4936E-06 | -8.5476E-08 | 2.8707E-09 | -4.2908E-11 |
| 13 | -1.1086E-05 | 1.0687E-06 | -7.356E-08 | 3.5218E-09 | -1.113E-10 | 2.0856E-12 | -1.7538E-14 |
| 14 | 2.8284E-06 | -3.0393E-07 | 2.3287E-08 | -1.2348E-09 | 4.2975E-11 | -8.8195E-13 | 8.0803E-15 |
| 15 | 3.7112E-06 | -3.284E-07 | 2.132E-08 | -9.8577E-10 | 3.0674E-11 | -5.743E-13 | 4.8751E-15 |
| 16 | 1.3708E-06 | -1.2497E-07 | 8.5717E-09 | -4.2171E-10 | 1.3901E-11 | -2.7297E-13 | 2.4022E-15 |
| 17 | -7.6743E-07 | 4.4473E-08 | -1.7862E-09 | 4.8739E-11 | -8.5996E-13 | 8.8169E-15 | -3.968E-17 |
| 18 | 3.323E-07 | -2.0053E-08 | 8.5016E-10 | -2.4693E-11 | 4.6765E-13 | -5.2054E-15 | 2.5873E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.779 | mm | 0.0271 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.263 | mm | 0.0501 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 90.48 | mm | 0.724 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.189 | mm | 0.114 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 639.761 | mm | 5.12 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -45.014 | mm | 0.36 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 54.246 | mm | 0.434 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 8.244 | mm | 0.066 | printed | TABLE-US-00004 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -201.979 | mm | 1.62 | printed | TABLE-US-00004 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -5.734 | mm | 0.0459 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants, aspheric terms.
- The printed F-number is 1.79, but the aspheric coefficients, printed to 5 digits up to the 30th
  order, lose all accuracy beyond about 1.6 mm from the axis, so the full aperture and the outermost
  field cannot be traced; a smaller aperture is used.
- Aperture: the text prints this F-number.
- Index: the patent does not say for which light it is. 3 of the 5 materials are known glasses and
  plastics that have this index at 555 nm (green), none at the d line: 1.518 is the glass with
  1.51680 at the d line.
