# Miniature camera lens, 4 elements, 1.92 mm, f/2.2

- lens: US8941933B2/embodiment-4
- source: US8941933B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.92
- f_number: 2.2
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing system". It
has 4 elements and 8 aspheric surfaces. The focal length is 1.92 mm at f/2.2, with a half field of
36.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.114 | air | stop |
| 2 | 0.833 | 0.483 | 1.565 / 54 | element 1, asphere |
| 3 | 5.272 | 0.243 | air | asphere |
| 4 | -1.171 | 0.19 | 1.65 / 21.4 | element 2, asphere |
| 5 | 6.221 | 0.03 | air | asphere |
| 6 | 4.721 | 0.312 | 1.565 / 54.5 | element 3, asphere |
| 7 | -0.978 | 0.03 | air | asphere |
| 8 | 2.194 | 0.557 | 1.535 / 55.7 | element 4, asphere |
| 9 | 0.859 | 0.3 | air | asphere |
| 10 | infinity | 0.145 | 1.517 / 64.2 |  |
| 11 | infinity | 0.179 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.36441 | -7.0737E-02 | -8.0265E-01 | 3.8226E+00 | -2.1392E+01 | 3.6587E+01 | -8.2236E+01 | 0 |
| 3 | 7.503 | -3.4798E-01 | -2.7351E+00 | 1.1838E+01 | -9.7736E+01 | 1.8572E+02 | 8.0622E+00 | 0 |
| 4 | -20 | -5.2413E+00 | 3.438E+01 | -2.5817E+02 | 1.0851E+03 | -1.9048E+03 | 8.9157E+02 | 0 |
| 5 | -19.994 | -3.0079E+00 | 6.5309E+00 | -1.7232E+01 | 5.8387E+01 | -2.5285E+01 | 1.8118E+01 | 0 |
| 6 | -3.8139 | 9.3631E-01 | -2.1209E+01 | 1.7023E+02 | -8.1928E+02 | 2.3464E+03 | -3.6997E+03 | 2.4556E+03 |
| 7 | -0.82617 | -9.2621E-02 | 5.4861E+00 | -1.5237E+01 | 1.9491E+01 | -1.209E+01 | 2.0476E+00 | 1.9389E-01 |
| 8 | -6.5514 | -2.4481E+00 | 7.0769E+00 | -1.1179E+01 | 1.4208E+01 | -1.598E+01 | 1.1984E+01 | -3.9355E+00 |
| 9 | -3.5494 | -1.2572E+00 | 3.0285E+00 | -5.7043E+00 | 7.2241E+00 | -5.7505E+00 | 2.5444E+00 | -4.7015E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.92 | mm | 0.00768 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.69 | mm | 0.0135 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.46 | mm | 0.0117 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.09 | mm | 0.0247 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
