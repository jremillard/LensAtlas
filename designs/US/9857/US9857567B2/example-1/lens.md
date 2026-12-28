# Wide-angle lens, 6 elements, 2.4 mm, f/2.3

- lens: US9857567B2/example-1
- source: US9857567B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.4
- f_number: 2.3
- half_field_deg: 56.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements and 6 aspheric surfaces. The focal length is 2.4 mm at f/2.3, with a half field of
56.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.1637 | 1.5072 | 1.72916 / 54.68 | element 1 |
| 2 | 4.3357 | 1.9262 | air |  |
| 3 | -22.0674 | 1.5028 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 3.1542 | 2.0548 | air | asphere |
| 5 | 79.1625 | 3.0315 | 1.834 / 37.34 | element 3 |
| 6 | -8.1095 | 1.5685 | air |  |
| 7 | infinity | 0.8554 | air | stop |
| 8 | 73.7537 | 1.9088 | 1.53112 / 55.3 | element 4, asphere |
| 9 | -8.8845 | 0.1076 | air | asphere |
| 10 | 4.1251 | 1.86 | 1.53112 / 55.3 | element 5, asphere |
| 11 | -3.011 | 0.1013 | air | asphere |
| 12 | -4.5243 | 1.5 | 1.95906 / 17.47 | element 6 |
| 13 | -22.9887 | 3.4699 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -638.80907 | -2.0669099E-18 | 1.4380625E-02 | 2.8980451E-04 | -1.8035031E-03 | -4.0483864E-04 | 3.0404371E-04 | 5.9951858E-05 |
| 4 | -0.09545104 | -5.8223475E-18 | 3.3027545E-02 | -4.2906902E-04 | -2.2251616E-03 | -3.0782956E-03 | 1.404547E-03 | 5.1032704E-04 |
| 8 | -2686.6241 | -4.4487105E-17 | -5.9278717E-05 | 6.0880794E-04 | 8.012273E-04 | -9.6855187E-04 | -5.4422072E-04 | 8.0391016E-05 |
| 9 | 7.4981204 | -1.4938872E-19 | -2.0425054E-02 | -1.7779162E-03 | 1.2469331E-02 | -4.5974803E-04 | -3.6362959E-03 | 2.1385286E-05 |
| 10 | -0.3562141 | 2.0116759E-18 | -2.3485358E-02 | 1.4560556E-03 | 1.2956495E-02 | -1.7517988E-03 | -4.3139127E-03 | 6.5617634E-04 |
| 11 | -0.12609608 | -6.9002226E-18 | 4.4979777E-03 | 1.1550579E-02 | -4.8564808E-03 | -5.5819804E-03 | 3.8230974E-03 | 2.342167E-03 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -3.4519061E-05 | -5.4051637E-06 | 2.5613476E-06 | 3.0706269E-07 | -1.2148328E-07 | -1.0506269E-08 | 3.4595272E-09 |
| 4 | -1.1641892E-04 | -3.8655989E-05 | -4.8313075E-05 | 1.1246354E-06 | 1.4323344E-05 | 4.2820777E-08 | -1.8150488E-06 |
| 8 | 1.4965159E-04 | -1.7324213E-05 | -1.972984E-05 | 1.9602881E-06 | 1.4481259E-06 | -1.1062737E-07 | -6.1396583E-08 |
| 9 | 6.4087785E-04 | -2.5451216E-06 | -6.8693765E-05 | 3.7196794E-07 | 4.5900158E-06 | -2.6524069E-08 | -1.8749492E-07 |
| 10 | 9.5946722E-04 | -1.4363346E-04 | -1.4259928E-04 | 1.9100862E-05 | 1.3443779E-05 | -1.5188692E-06 | -7.4642904E-07 |
| 11 | -1.8433968E-03 | -5.9272795E-04 | 5.3523446E-04 | 9.2574531E-05 | -9.6011554E-05 | -8.8097932E-06 | 1.0367141E-05 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 1.9856391E-10 | -5.2666556E-11 | -1.5921881E-12 | 3.1858511E-13 |
| 4 | -1.953658E-09 | 1.1513508E-07 | -3.5292782E-11 | -2.9165384E-09 |
| 8 | 3.1157271E-09 | 1.4100682E-09 | -3.4967751E-11 | -1.3620941E-11 |
| 9 | 9.1471149E-10 | 4.2807384E-09 | -1.2341116E-11 | -4.1845315E-11 |
| 10 | 6.6647968E-08 | 2.1520824E-08 | -1.2440238E-09 | -2.3651365E-10 |
| 11 | 4.6749657E-07 | -6.1338478E-07 | -1.06169E-08 | 1.5221997E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
