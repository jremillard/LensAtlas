# Miniature camera lens, 7 elements, 6.324 mm, f/1.89

- lens: US12242034B2/table-3
- source: US12242034B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.324
- f_number: 1.89
- half_field_deg: 42.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens
system". It has 7 elements and 14 aspheric surfaces. The focal length is 6.324 mm at f/1.89, with a
half field of 42.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- F-number 1.89 (focal length divided by entrance pupil diameter).
- Half field: 42.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.408 | 0.874 | 1.546 / 55.990 | element 1, asphere |
| 2 | 15.055 | 0.051 | air | asphere |
| 3 | 14.435 | 0.27 | 1.679 / 19.238 | element 2, asphere |
| 4 | 5.749 | 0.382 | air | asphere |
| 5 | -34.689 | 0.359 | 1.571 / 37.403 | element 3, asphere |
| 6 | -12.489 | 0.192 | air | asphere |
| 7 | -76.695 | 0.32 | 1.668 / 20.377 | element 4, asphere |
| 8 | 31.906 | 0.483 | air | asphere |
| 9 | 9.092 | 0.33 | 1.641 / 23.959 | element 5, asphere |
| 10 | 7.232 | 0.594 | air | asphere |
| 11 | 3.802 | 0.582 | 1.546 / 55.990 | element 6, asphere |
| 12 | 13.172 | 0.974 | air | asphere |
| 13 | 10.110 | 0.505 | 1.537 / 55.735 | element 7, asphere |
| 14 | 2.360 | 0.253 | air | asphere |
| 15 | infinity | 0.11 | 1.519 / 64.197 | filter or cover glass |
| 16 | infinity | 0.797 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.634717 | 2.1227E-02 | -8.6548E-02 | 2.0973E-01 | -1.58831E-01 | -3.45405E-01 | 1.111237E+00 | -1.519804E+00 | 1.283037E+00 | -7.27811E-01 | 2.83697E-01 | -7.5223E-02 | 1.2991E-02 | -1.32E-03 | 6E-05 |
| 2 | 2.551979 | 6.6865E-02 | -5.90684E-01 | 2.767052E+00 | -8.275911E+00 | 1.6715368E+01 | -2.3527648E+01 | 2.3570391E+01 | -1.7006821E+01 | 8.855724E+00 | -3.296264E+00 | 8.55035E-01 | -1.46781E-01 | 1.4984E-02 | -6.89E-04 |
| 3 | 47.386598 | 2.639E-03 | -6.7703E-02 | 3.11017E-01 | -1.081336E+00 | 2.715026E+00 | -4.676358E+00 | 5.555517E+00 | -4.625523E+00 | 2.722385E+00 | -1.127699E+00 | 3.21632E-01 | -6.0101E-02 | 6.617E-03 | -3.25E-04 |
| 4 | 4.96909 | 8.2881E-02 | -9.36894E-01 | 5.752979E+00 | -2.2165425E+01 | 5.7010537E+01 | -1.0184862E+02 | 1.29515786E+02 | -1.1871684E+02 | 7.8561501E+01 | -3.7142529E+01 | 1.2217832E+01 | -2.652457E+00 | 3.41117E-01 | -1.965E-02 |
| 5 | -98.232437 | 1.8761E-02 | -2.75234E-01 | 1.79693E+00 | -7.238294E+00 | 1.9154554E+01 | -3.470726E+01 | 4.4052856E+01 | -3.9534026E+01 | 2.5006436E+01 | -1.0950201E+01 | 3.190511E+00 | -5.71606E-01 | 5.309E-02 | -1.544E-03 |
| 6 | 63.605823 | -3.615E-02 | 4.16108E-01 | -2.765501E+00 | 1.1425459E+01 | -3.0912557E+01 | 5.7029646E+01 | -7.3729272E+01 | 6.7797994E+01 | -4.4485746E+01 | 2.0636374E+01 | -6.597701E+00 | 1.380381E+00 | -1.6982E-01 | 9.3E-03 |
| 7 | 0 | 2.6491E-02 | -7.85551E-01 | 4.942113E+00 | -1.8769658E+01 | 4.7072293E+01 | -8.1787391E+01 | 1.01090361E+02 | -9.0055748E+01 | 5.7922772E+01 | -2.6621627E+01 | 8.516259E+00 | -1.799332E+00 | 2.25502E-01 | -1.2689E-02 |
| 8 | -11.134866 | -8.1926E-02 | 2.6915E-01 | -1.27007E+00 | 4.240135E+00 | -9.797337E+00 | 1.5909321E+01 | -1.8490235E+01 | 1.5538441E+01 | -9.447086E+00 | 4.111231E+00 | -1.247484E+00 | 2.5049E-01 | -2.9895E-02 | 1.604E-03 |
| 9 | 0 | -8.1114E-02 | -8.4891E-02 | 5.93057E-01 | -1.592139E+00 | 2.716277E+00 | -3.200468E+00 | 2.684632E+00 | -1.624894E+00 | 7.10569E-01 | -2.22069E-01 | 4.8284E-02 | -6.926E-03 | 5.88E-04 | -2.2E-05 |
| 10 | 0 | -1.13411E-01 | 7.6361E-02 | -4.9757E-02 | 3.0474E-02 | -1.3679E-02 | 2.579E-03 | 1.159E-03 | -1.11E-03 | 4.47E-04 | -1.11E-04 | 1.8E-05 | -2E-06 | 0 | 0 |
| 11 | -9.151978 | -2.098E-03 | 1.977E-03 | -1.1932E-02 | 1.0668E-02 | -5.591E-03 | 1.946E-03 | -4.67E-04 | 7.8E-05 | -9E-06 | 1E-06 | 0 | 0 | 0 | 0 |
| 12 | 9.774567 | 2.3038E-02 | -5.425E-03 | -5.398E-03 | 4.467E-03 | -1.843E-03 | 5.02E-04 | -9.6E-05 | 1.3E-05 | -1E-06 | 0 | 0 | 0 | 0 | 0 |
| 13 | -58.794882 | -8.4616E-02 | 3.5999E-02 | -1.2392E-02 | 3.606E-03 | -7.86E-04 | 1.22E-04 | -1.3E-05 | 1E-06 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | -2.352981 | -9.4832E-02 | 4.2839E-02 | -1.5799E-02 | 4.447E-03 | -9.32E-04 | 1.45E-04 | -1.7E-05 | 1E-06 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.324 | mm | 0.0253 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 6.2 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- The text only says that the stop is between the second and the third lens, as an example. Surface
  5 is our choice.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
