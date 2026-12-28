# Miniature camera lens, 6 elements, 4 mm, f/1.8

- lens: US10310222B2/table-1
- source: US10310222B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 1.8
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Apple, Inc. from the patent "Imaging lens system". It has 6 elements and
12 aspheric surfaces. The focal length is 4 mm at f/1.8, with a half field of 38 degrees.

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
| 1 | infinity | 0.2967 | air |  |
| 2 | infinity | -0.2967 | air | stop |
| 3 | 2.2001 | 0.5857 | 1.545 / 56 | element 1, asphere |
| 4 | 7.8533 | 0.3165 | air | asphere |
| 5 | 3.9452 | 0.254 | 1.64 / 23.5 | element 2, asphere |
| 6 | 1.8392 | 0.1433 | air | asphere |
| 7 | 3.7628 | 0.6553 | 1.545 / 56 | element 3, asphere |
| 8 | -9.1748 | 0.31 | air | asphere |
| 9 | -4.8096 | 0.5241 | 1.545 / 56 | element 4, asphere |
| 10 | 9.234 | 0.1 | air | asphere |
| 11 | 1.4328 | 0.5271 | 1.545 / 56 | element 5, asphere |
| 12 | 4.9841 | 0.4706 | air | asphere |
| 13 | 1.7349 | 0.45 | 1.545 / 56 | element 6, asphere |
| 14 | 1.0513 | 0.3034 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | -0.000645 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.94742E-03 | 3.01649E-03 | 7.79493E-03 | -1.6173E-02 | 1.51498E-02 | -5.33754E-03 | 0 |
| 4 | 0 | -3.0643E-02 | 3.08167E-02 | -1.92082E-02 | -2.31225E-03 | 1.13409E-02 | -7.34768E-03 | 0 |
| 5 | 0 | -2.34868E-01 | 1.52848E-01 | -5.71983E-02 | -2.28201E-02 | 3.238E-02 | -1.47561E-02 | 0 |
| 6 | 0 | -2.4244E-01 | 1.79201E-01 | -1.26144E-01 | 6.61102E-02 | -2.65255E-02 | 4.54964E-03 | 0 |
| 7 | 0 | -6.40257E-03 | -7.56965E-03 | -2.69463E-02 | 3.07352E-02 | -2.02858E-02 | 4.61602E-03 | 0 |
| 8 | 0 | -1.13243E-02 | 2.65339E-02 | -4.56762E-02 | 2.14388E-02 | -8.08709E-03 | 1.67454E-03 | 0 |
| 9 | 0 | -6.24328E-02 | 1.07479E-01 | -1.29872E-01 | 9.49171E-02 | -3.91544E-02 | 8.339E-03 | -2.96682E-04 |
| 10 | 0 | -3.558E-01 | 2.75575E-01 | -1.54492E-01 | 5.96377E-02 | -1.43857E-02 | 4.49095E-03 | -1.59437E-03 |
| 11 | -1 | -1.33939E-01 | 6.65563E-02 | -4.72003E-02 | -5.72527E-03 | 2.25401E-02 | -1.11988E-02 | 2.26626E-03 |
| 12 | 0 | 1.76831E-01 | -1.48911E-01 | 2.53123E-02 | 1.70834E-02 | -1.1503E-02 | 3.00751E-03 | -3.78263E-04 |
| 13 | -1 | -3.35772E-01 | 9.43709E-02 | 5.16187E-02 | -7.01966E-02 | 3.50377E-02 | -9.52759E-03 | 1.4743E-03 |
| 14 | -1 | -4.107E-01 | 2.52834E-01 | -1.22801E-01 | 4.26734E-02 | -1.02969E-02 | 1.69864E-03 | -1.83493E-04 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -1.6441E-04 | 0 |
| 10 | 2.27097E-04 | 0 |
| 11 | -1.64895E-04 | 0 |
| 12 | 1.87296E-05 | 1.19759E-08 |
| 13 | -1.2178E-04 | 4.16141E-06 |
| 14 | 1.16681E-05 | -3.29217E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
