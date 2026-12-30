# Miniature camera lens, 6 elements, 4.276 mm, f/2.04

- lens: US10007091B2/table-7
- source: US10007091B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.276
- f_number: 2.04
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AO ETHER OPTRONICS (SHENZHEN) LIMITED from the patent "Lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.276 mm at f/2.04.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.04 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.33212 | air | stop |
| 2 | 1.905528 | 0.540911 | 1.666 / 55.066 | element 1, asphere |
| 3 | 6.016700 | 0.136277 | air | asphere |
| 4 | 7.152222 | 0.24 | 1.640 / 23.527 | element 2, asphere |
| 5 | 3.150216 | 0.362078 | air | asphere |
| 6 | 30.000000 | 0.621125 | 1.535 / 55.711 | element 3, asphere |
| 7 | -5.740368 | 0.176538 | air | asphere |
| 8 | -3.074355 | 0.27359 | 1.640 / 23.527 | element 4, asphere |
| 9 | -5.785661 | 0.280502 | air | asphere |
| 10 | -35.501860 | 0.583695 | 1.535 / 55.711 | element 5, asphere |
| 11 | -1.514786 | 0.484362 | air | asphere |
| 12 | -2.877702 | 0.542479 | 1.535 / 55.711 | element 6, asphere |
| 13 | 2.522926 | 0.213869 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.167 | filter or cover glass |
| 15 | infinity | 0.680262 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.81688 | 1.7935E-02 | 1.3283E-02 | -2.86E-03 | -3E-04 | 4.457E-03 | -1.04E-03 |
| 3 | 5.263002 | -4.665E-02 | 3.0028E-02 | 3.6002E-02 | -9.565E-02 | 9.4791E-02 | -3.67E-02 |
| 4 | -22.9882 | -1.3254E-01 | 1.57434E-01 | -6.024E-02 | -4.892E-02 | 8.1115E-02 | -3.988E-02 |
| 5 | -10.5294 | -5.257E-02 | 1.29335E-01 | -8.867E-02 | 6.4475E-02 | -3.896E-02 | 1.5469E-02 |
| 6 | 6.324669 | -5.627E-02 | -6.234E-02 | 3.3089E-02 | 4.8355E-02 | -1.326E-01 | 7.2517E-02 |
| 7 | -90.0001 | -6.32E-02 | -8.129E-02 | 1.4747E-02 | 1.2894E-02 | -1.101E-02 | 3.732E-03 |
| 8 | 3.608043 | 3.9541E-02 | -1.6214E-01 | 1.35774E-01 | -5.518E-02 | 2.1801E-02 | -4.87E-03 |
| 9 | 0 | -3.738E-02 | -6.05E-02 | 6.0356E-02 | -1.733E-02 | -5.2E-04 | 9.28E-04 |
| 10 | -1.0241 | -5.6E-02 | 4.35E-04 | 5.86E-04 | 7.61E-04 | -1.65E-03 | 4.67E-04 |
| 11 | -0.72238 | 6.9092E-02 | -2.638E-02 | 1.8292E-02 | -5.31E-03 | 7.01E-04 | -3.9E-05 |
| 12 | 0 | -2.191E-02 | 1.3075E-02 | -1E-03 | -4.7E-05 | 6.47E-06 | 1.55E-07 |
| 13 | -15.1597 | -3.625E-02 | 8.696E-03 | -1.77E-03 | 2.16E-04 | -1.6E-05 | 5.53E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.276 | mm | 0.0171 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- K of surface 13 is printed as 15.1597. The other embodiments have negative values there, and only
  -15.1597 gives a sharp picture. The minus sign is entered.
