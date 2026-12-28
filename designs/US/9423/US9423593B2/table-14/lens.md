# Miniature camera lens, 5 elements, 4.1 mm, f/2.2

- lens: US9423593B2/table-14
- source: US9423593B2
- example: Table 14, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 2.2
- half_field_deg: 34.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It
has 5 elements and 10 aspheric surfaces. The focal length is 4.1 mm at f/2.2, with a half field of
34.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.789 | 0.27 | 1.635 / 24 | element 1, asphere |
| 2 | 1.136 | 0.06 | air | asphere |
| 3 | 1.211 | 0.63 | 1.544 / 56.1 | element 2, asphere |
| 4 | -22.704 | 0 | air | asphere |
| 5 | infinity | 0.05 | air | stop in the patent, stop |
| 6 | 2.689 | 0.27 | 1.635 / 24 | element 3, asphere |
| 7 | 1.943 | 0.95 | air | asphere |
| 8 | -4.789 | 0.61 | 1.544 / 56.1 | element 4, asphere |
| 9 | -1.177 | 0.28 | air | asphere |
| 10 | -3.256 | 0.4 | 1.544 / 56.1 | element 5, asphere |
| 11 | 1.91487 | 0.23 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.72 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -3.66521 | -5.1284E-02 | 6.87451E-02 | -6.829E-02 | 5.35837E-02 | -1.6149E-02 |
| 2 | -3.467763 | -3.407E-02 | 3.51119E-02 | -3.7097E-02 | 6.72905E-02 | 0 |
| 3 | -2.55948 | 1.53702E-02 | 3.78575E-02 | -7.812E-02 | 4.93466E-02 | 0 |
| 4 | 0 | 4.61923E-02 | -1.62695E-01 | 4.9779E-02 | 5.19543E-02 | -3.4547E-02 |
| 6 | 0 | -1.622E-02 | -1.15379E-01 | 1.5885E-03 | 2.336525E-01 | -1.19732E-01 |
| 7 | -8.51905 | 9.76116E-02 | -1.13339E-01 | 1.202049E-01 | -6.2109E-02 | 9.68946E-02 |
| 8 | 16.6167 | -5.763E-02 | 3.0638E-02 | -1.4917E-01 | 1.55924E-01 | -8.249E-02 |
| 9 | -0.54706 | 1.66092E-01 | -1.3398E-01 | 9.8135E-02 | -4.502E-02 | 9.864E-03 |
| 10 | 0 | -5.256E-02 | 4.4848E-02 | -9.29E-03 | 5.87E-04 | 0 |
| 11 | -15.2671 | -7.943E-02 | 3.3454E-02 | -1.084E-02 | 1.88E-03 | -1.32E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
