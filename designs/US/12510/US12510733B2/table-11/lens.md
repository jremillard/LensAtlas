# Miniature camera lens, 7 elements, 6.313 mm

- lens: US12510733B2/table-11
- source: US12510733B2
- example: Table 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.313
- half_field_deg: 42.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 6.313 mm, with a half field
of 42.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 42.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.310 | 0.955 | 1.544 / 56.1 | element 1, asphere |
| 2 | 8.279 | 0.134 | air | asphere |
| 3 | 11.300 | 0.23 | 1.680 / 18.4 | element 2, asphere |
| 4 | 5.653 | 0.326 | air | asphere |
| 5 | 17.428 | 0.296 | 1.544 / 56.1 | element 3, asphere |
| 6 | 304.535 | 0.264 | air | asphere |
| 7 | -14.545 | 0.429 | 1.680 / 18.4 | element 4, asphere |
| 8 | -46.441 | 0.429 | air | asphere |
| 9 | 169.531 | 0.3 | 1.614 / 25.9 | element 5, asphere |
| 10 | 40.139 | 0.516 | air | asphere |
| 11 | 3.679 | 0.57 | 1.567 / 38.0 | element 6, asphere |
| 12 | 12.478 | 1.059 | air | asphere |
| 13 | 7.029 | 0.505 | 1.535 / 56.1 | element 7, asphere |
| 14 | 2.018 | 0.264 | air | asphere |
| 15 | infinity | 0.11 | 1.518 / 64.2 | filter or cover glass |
| 16 | infinity | 0.722 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.365348 | 4.418E-03 | -2.53E-04 | 6.651E-03 | -1.8465E-02 | 3.4847E-02 | -4.6743E-02 | 4.5508E-02 | -3.2239E-02 | 1.6533E-02 | -6.055E-03 | 1.542E-03 | -2.59E-04 | 2.6E-05 | -1E-06 |
| 2 | 9.898636 | -4.118E-03 | 6.477E-03 | -2.7098E-02 | 9.4906E-02 | -2.21256E-01 | 3.6023E-01 | -4.20733E-01 | 3.55425E-01 | -2.16619E-01 | 9.4042E-02 | -2.8302E-02 | 5.603E-03 | -6.55E-04 | 3.4E-05 |
| 3 | 46.563996 | -5.583E-03 | 3.613E-03 | 1.8223E-02 | -7.3809E-02 | 1.83121E-01 | -3.14996E-01 | 3.8245E-01 | -3.31847E-01 | 2.07232E-01 | -9.28E-02 | 2.9213E-02 | -6.167E-03 | 7.87E-04 | -4.6E-05 |
| 4 | 3.918387 | -2.318E-03 | 3.6576E-02 | -2.46799E-01 | 1.194829E+00 | -3.729425E+00 | 7.898921E+00 | -1.172547E+01 | 1.2402915E+01 | -9.381042E+00 | 5.02525E+00 | -1.85721E+00 | 4.49069E-01 | -6.3703E-02 | 4E-03 |
| 5 | 0 | -9.323E-03 | -8.7089E-02 | 6.06598E-01 | -2.636102E+00 | 7.730494E+00 | -1.5936572E+01 | 2.3632479E+01 | -2.5478735E+01 | 1.9976395E+01 | -1.1263798E+01 | 4.447477E+00 | -1.166814E+00 | 1.82682E-01 | -1.2918E-02 |
| 6 | 99 | -2.3903E-02 | 2.9153E-02 | -2.30431E-01 | 1.086301E+00 | -3.35052E+00 | 7.071232E+00 | -1.048984E+01 | 1.1097456E+01 | -8.39658E+00 | 4.500061E+00 | -1.664233E+00 | 4.0275E-01 | -5.7179E-02 | 3.592E-03 |
| 7 | 0 | -3.155E-02 | -1.13652E-01 | 8.92345E-01 | -4.182452E+00 | 1.2794939E+01 | -2.706737E+01 | 4.0792801E+01 | -4.4425E+01 | 3.5038244E+01 | -1.981445E+01 | 7.828281E+00 | -2.050902E+00 | 3.20053E-01 | -2.2515E-02 |
| 8 | 0 | -3.4083E-02 | 1.4883E-02 | -3.4146E-02 | 7.2486E-02 | -1.33728E-01 | 1.79785E-01 | -1.67863E-01 | 1.06931E-01 | -4.5003E-02 | 1.1408E-02 | -1.172E-03 | -1.85E-04 | 6.8E-05 | -6E-06 |
| 9 | 0 | -7.23E-02 | 3.7424E-02 | 7.697E-03 | -1.022E-01 | 2.21608E-01 | -2.89532E-01 | 2.55307E-01 | -1.57231E-01 | 6.8193E-02 | -2.0647E-02 | 4.248E-03 | -5.62E-04 | 4.3E-05 | -1E-06 |
| 10 | -99 | -1.02667E-01 | 8.7064E-02 | -1.30316E-01 | 1.8794E-01 | -2.04325E-01 | 1.61237E-01 | -9.2474E-02 | 3.8641E-02 | -1.172E-02 | 2.547E-03 | -3.86E-04 | 3.9E-05 | -2E-06 | 0 |
| 11 | -16.7693 | 4.445E-03 | 1.279E-03 | -1.9355E-02 | 1.9807E-02 | -1.1928E-02 | 4.854E-03 | -1.383E-03 | 2.78E-04 | -3.9E-05 | 4E-06 | 0 | 0 | 0 | 0 |
| 12 | -15.143543 | 9.1E-05 | 1.2894E-02 | -2.1261E-02 | 1.4037E-02 | -5.873E-03 | 1.71E-03 | -3.55E-04 | 5.3E-05 | -5E-06 | 0 | 0 | 0 | 0 | 0 |
| 13 | 1.099369 | -1.49332E-01 | 7.1055E-02 | -2.8184E-02 | 8.278E-03 | -1.716E-03 | 2.55E-04 | -2.8E-05 | 2E-06 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | -8.18446 | -6.5353E-02 | 2.6482E-02 | -8.1E-03 | 1.623E-03 | -1.92E-04 | 8E-06 | 1E-06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.313 | mm | 0.0253 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
