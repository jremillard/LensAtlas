# Miniature camera lens, 5 elements, 2.82 mm, f/2.23

- lens: US8810921B1/embodiment-7
- source: US8810921B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.82
- f_number: 2.23
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.82 mm at f/2.23, with a half field
of 38.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.843 | 0.311 | 1.514 / 56.8 | element 1, asphere |
| 2 | 1.783 | 0.069 | air | asphere |
| 3 | infinity | 0.032 | air | stop |
| 4 | 1.625 | 0.38 | 1.544 / 55.9 | element 2, asphere |
| 5 | 16.013 | 0.293 | air | asphere |
| 6 | -3.319 | 0.318 | 1.639 / 23.5 | element 3, asphere |
| 7 | 24.85 | 0.078 | air | asphere |
| 8 | -2.857 | 0.867 | 1.514 / 56.8 | element 4, asphere |
| 9 | -0.734 | 0.231 | air | asphere |
| 10 | 1.555 | 0.352 | 1.542 / 41.8 | element 5, asphere |
| 11 | 0.662 | 0.7 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.46 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -12.943 | 1.6464E-01 | 1.3533E-02 | -1.5575E+00 | 6.752E+00 | -1.4938E+01 | 1.6594E+01 | -7.46E+00 |
| 2 | -9.7245 | -1.6063E-01 | -1.7625E-01 | 9.989E-01 | -3.8559E+00 | 5.9804E+00 | -3.3622E+00 | 3.6972E-01 |
| 4 | -6.7286 | -1.7254E-01 | -3.3686E-01 | 7.6936E-01 | -3.6923E+00 | 6.3774E+00 | -3.9674E+00 | 6.7045E-01 |
| 5 | 4.9976 | -2.4961E-01 | -2.7965E-01 | 6.1107E-02 | -1.1995E+00 | 3.9247E+00 | -3.4697E+00 | 1.1245E+00 |
| 6 | 4.9089 | -3.9911E-01 | -6.3042E-01 | 1.3675E+00 | -3.219E+00 | 8.1078E+00 | -8.3968E+00 | 3.1096E+00 |
| 7 | -23.67 | -1.4002E-01 | 4.0551E-01 | -2.0744E+00 | 3.8167E+00 | -3.2486E+00 | 1.2765E+00 | -1.6501E-01 |
| 8 | -4.9061 | 1.2448E-01 | 6.9127E-01 | -3.2389E+00 | 5.6032E+00 | -4.7949E+00 | 2.071E+00 | -3.6334E-01 |
| 9 | -3.1243 | -2.9114E-01 | 3.1123E-01 | -2.4032E-01 | 7.1085E-02 | 1.3609E-01 | -9.5659E-02 | 1.4495E-02 |
| 10 | -0.45274 | -3.3285E-01 | 1.7854E-01 | -8.1438E-02 | 2.75E-02 | -7.0051E-03 | 1.183E-03 | -1.0783E-04 |
| 11 | -3.4531 | -1.7072E-01 | 1.1118E-01 | -5.7636E-02 | 2.0164E-02 | -4.4314E-03 | 5.3688E-04 | -2.5912E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.82 | mm | 0.0113 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 140.84 | mm | 1.13 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.29 | mm | 0.0263 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.56 | mm | 0.0365 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.69 | mm | 0.0135 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.47 | mm | 0.0198 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
