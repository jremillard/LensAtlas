# Miniature camera lens, 6 elements, 4 mm, f/1.6

- lens: US10310222B2/table-12
- source: US10310222B2
- example: Table 12, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 1.6
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Apple, Inc. from the patent "Imaging lens system". It has 6 elements and
12 aspheric surfaces. The focal length is 4 mm at f/1.6, with a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3951 | air |  |
| 2 | infinity | -0.3951 | air | stop |
| 3 | 2.1756 | 0.6544 | 1.545 / 56 | element 1, asphere |
| 4 | 5.6999 | 0.3229 | air | asphere |
| 5 | 3.3679 | 0.254 | 1.64 / 23.5 | element 2, asphere |
| 6 | 1.7398 | 0.1 | air | asphere |
| 7 | 2.8649 | 0.6055 | 1.545 / 56 | element 3, asphere |
| 8 | 23.5583 | 0.31 | air | asphere |
| 9 | -17.2738 | 0.5743 | 1.545 / 56 | element 4, asphere |
| 10 | 6.8186 | 0.1 | air | asphere |
| 11 | 1.4008 | 0.4636 | 1.545 / 56 | element 5, asphere |
| 12 | 3.8035 | 0.4723 | air | asphere |
| 13 | 1.7499 | 0.4732 | 1.545 / 56 | element 6, asphere |
| 14 | 1.1282 | 0.3099 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | -0.000359 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.25223E-04 | -2.99609E-03 | 1.71973E-02 | -2.19341E-02 | 1.36537E-02 | -3.29595E-03 | 0 |
| 4 | 0 | -3.20105E-02 | 1.77708E-02 | 5.96848E-03 | -2.41576E-02 | 1.83625E-02 | -5.66392E-03 | 0 |
| 5 | 0 | -2.27371E-01 | 1.50516E-01 | -7.09038E-02 | 5.67661E-03 | 9.22668E-03 | -4.7232E-03 | 0 |
| 6 | 0 | -2.47448E-01 | 1.6961E-01 | -9.69671E-02 | 3.22901E-02 | -6.77602E-03 | 2.57212E-04 | 0 |
| 7 | 0 | -2.23168E-02 | -9.22651E-03 | 1.9283E-03 | 4.78187E-04 | -3.74586E-03 | 1.04105E-03 | 0 |
| 8 | 0 | -8.5273E-03 | 2.3249E-02 | -4.2622E-02 | 2.6141E-02 | -1.24657E-02 | 2.65686E-03 | 0 |
| 9 | 0 | -5.59557E-02 | 9.97637E-02 | -1.37635E-01 | 1.24323E-01 | -6.95136E-02 | 2.16548E-02 | -2.98219E-03 |
| 10 | 0 | -3.61595E-01 | 3.28701E-01 | -2.617E-01 | 1.7764E-01 | -9.19553E-02 | 3.35442E-02 | -7.25386E-03 |
| 11 | -1 | -1.46903E-01 | 1.11619E-01 | -1.06318E-01 | 4.50646E-02 | -6.39219E-03 | -1.42573E-03 | 5.56361E-04 |
| 12 | 0 | 1.45204E-01 | -1.11738E-01 | 5.16617E-03 | 2.29024E-02 | -1.21388E-02 | 2.93462E-03 | -3.52166E-04 |
| 13 | -1 | -3.03107E-01 | 8.28582E-02 | 2.9258E-02 | -3.59895E-02 | 1.5359E-02 | -3.62246E-03 | 4.94594E-04 |
| 14 | -1 | -3.39529E-01 | 1.78823E-01 | -7.30192E-02 | 2.13374E-02 | -4.44491E-03 | 6.67665E-04 | -7.01913E-05 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 6.54872E-05 | 0 |
| 10 | 6.7025E-04 | 0 |
| 11 | -4.7257E-05 | 0 |
| 12 | 1.67609E-05 | 1.19759E-08 |
| 13 | -3.66706E-05 | 1.14499E-06 |
| 14 | 4.59102E-06 | -1.37488E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
