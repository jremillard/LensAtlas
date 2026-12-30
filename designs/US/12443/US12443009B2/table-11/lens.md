# Miniature camera lens, 8 elements, 7.23 mm

- lens: US12443009B2/table-11
- source: US12443009B2
- example: Table 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.23
- half_field_deg: 43.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 8 elements and 16 aspheric surfaces. The focal length is 7.23 mm, with a half field
of 43.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 43.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.635 | 0.878 | 1.544 / 56.0 | element 1, asphere |
| 2 | 9.007 | 0.025 | air | asphere |
| 3 | 4.490 | 0.22 | 1.680 / 18.2 | element 2, asphere |
| 4 | 3.101 | 0.232 | air | asphere |
| 5 | 6.974 | 0.477 | 1.535 / 55.7 | element 3, asphere |
| 6 | 16.576 | 0.463 | air | asphere |
| 7 | 662.033 | 0.281 | 1.680 / 18.2 | element 4, asphere |
| 8 | -332.471 | 0.131 | air | asphere |
| 9 | -7.659 | 0.309 | 1.535 / 55.7 | element 5, asphere |
| 10 | -8.922 | 0.554 | air | asphere |
| 11 | 12.649 | 0.34 | 1.614 / 25.9 | element 6, asphere |
| 12 | 7.003 | 0.32 | air | asphere |
| 13 | 6.009 | 0.453 | 1.567 / 37.4 | element 7, asphere |
| 14 | -43.227 | 1.406 | air | asphere |
| 15 | -27.274 | 0.55 | 1.535 / 55.7 | element 8, asphere |
| 16 | 3.252 | 0.3 | air | asphere |
| 17 | infinity | 0.11 | 1.517 / 64.2 | filter or cover glass |
| 18 | infinity | 0.77 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.943 | 1.758E-02 | -6.172E-02 | 1.956E-01 | -3.893E-01 | 5.236E-01 | -4.961E-01 | 3.394E-01 | -1.696E-01 | 6.186E-02 | -1.628E-02 | 3.009E-03 | -3.7E-04 | 2.714E-05 | -8.982E-07 |
| 2 | 21.06 | -7.35E-04 | -7.034E-02 | 3.503E-01 | -9.227E-01 | 1.57E+00 | -1.845E+00 | 1.547E+00 | -9.397E-01 | 4.147E-01 | -1.316E-01 | 2.926E-02 | -4.324E-03 | 3.815E-04 | -1.52E-05 |
| 3 | -20.58 | -2.142E-03 | -1.76E-02 | 1.163E-01 | -2.873E-01 | 4.415E-01 | -4.678E-01 | 3.573E-01 | -2.012E-01 | 8.419E-02 | -2.597E-02 | 5.755E-03 | -8.667E-04 | 7.93E-05 | -3.318E-06 |
| 4 | -5.41 | 7.856E-04 | -5.626E-02 | 2.485E-01 | -5.783E-01 | 8.652E-01 | -8.672E-01 | 5.861E-01 | -2.591E-01 | 6.617E-02 | -3.858E-03 | -3.408E-03 | 1.212E-03 | -1.78E-04 | 1.035E-05 |
| 5 | 4.34 | -1.601E-02 | 1.067E-01 | -4.237E-01 | 1.139E+00 | -2.123E+00 | 2.872E+00 | -2.878E+00 | 2.148E+00 | -1.187E+00 | 4.777E-01 | -1.357E-01 | 2.574E-02 | -2.92E-03 | 1.497E-04 |
| 6 | -24.92 | 3.244E-03 | -6.199E-03 | -3.835E-02 | 3.692E-01 | -1.311E+00 | 2.805E+00 | -4.012E+00 | 3.991E+00 | -2.8E+00 | 1.381E+00 | -4.679E-01 | 1.037E-01 | -1.354E-02 | 7.881E-04 |
| 7 | -99 | 5.825E-03 | -2.787E-01 | 1.583E+00 | -6.055E+00 | 1.558E+01 | -2.78E+01 | 3.518E+01 | -3.201E+01 | 2.099E+01 | -9.83E+00 | 3.206E+00 | -6.913E-01 | 8.86E-02 | -5.109E-03 |
| 8 | -99 | 2.691E-03 | -4.795E-02 | 4.444E-02 | -1.239E-02 | -4.27E-02 | 8.203E-02 | -8.533E-02 | 6.52E-02 | -3.866E-02 | 1.709E-02 | -5.283E-03 | 1.061E-03 | -1.233E-04 | 6.271E-06 |
| 9 | 4.744 | 2.296E-02 | -3.313E-02 | 5.044E-02 | -1.307E-01 | 2.654E-01 | -3.648E-01 | 3.41E-01 | -2.193E-01 | 9.772E-02 | -3.008E-02 | 6.282E-03 | -8.503E-04 | 6.746E-05 | -2.387E-06 |
| 10 | 9.055 | -2.946E-03 | 2.048E-02 | -9.243E-02 | 1.8E-01 | -2.118E-01 | 1.643E-01 | -8.722E-02 | 3.23E-02 | -8.402E-03 | 1.525E-03 | -1.89E-04 | 1.521E-05 | -7.164E-07 | 1.497E-08 |
| 11 | -8.064 | -2.23E-02 | -8.473E-02 | 2.299E-01 | -3.522E-01 | 3.559E-01 | -2.513E-01 | 1.273E-01 | -4.675E-02 | 1.247E-02 | -2.386E-03 | 3.186E-04 | -2.814E-05 | 1.473E-06 | -3.452E-08 |
| 12 | 2.753 | -5.333E-02 | -3.706E-02 | 1.203E-01 | -1.764E-01 | 1.649E-01 | -1.053E-01 | 4.735E-02 | -1.522E-02 | 3.505E-03 | -5.73E-04 | 6.477E-05 | -4.808E-06 | 2.108E-07 | -4.132E-09 |
| 13 | 2.315 | -1.955E-02 | -2.156E-02 | 3.689E-02 | -4.344E-02 | 3.131E-02 | -1.463E-02 | 4.699E-03 | -1.071E-03 | 1.751E-04 | -2.041E-05 | 1.654E-06 | -8.846E-08 | 2.805E-09 | -3.992E-11 |
| 14 | 96.85 | 6.421E-03 | -3.342E-03 | 2.098E-03 | -6.081E-03 | 4.994E-03 | -2.119E-03 | 5.632E-04 | -1.014E-04 | 1.279E-05 | -1.136E-06 | 6.99E-08 | -2.837E-09 | 6.842E-11 | -7.428E-13 |
| 15 | 2.795 | -9.791E-02 | 5.528E-02 | -2.31E-02 | 6.504E-03 | -1.235E-03 | 1.637E-04 | -1.556E-05 | 1.078E-06 | -5.461E-08 | 2.002E-09 | -5.174E-11 | 8.948E-13 | -9.297E-15 | 4.389E-17 |
| 16 | -12.391 | -6.704E-02 | 3.529E-02 | -1.279E-02 | 3.147E-03 | -5.45E-04 | 6.83E-05 | -6.29E-06 | 4.281E-07 | -2.145E-08 | 7.801E-10 | -2E-11 | 3.425E-13 | -3.513E-15 | 1.633E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.23 | mm | 0.0289 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
