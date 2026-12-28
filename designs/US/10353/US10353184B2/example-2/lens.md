# Zoom lens, 11 elements, 9.192 to 25.233 mm, f/1.48 to 2.94

- lens: US10353184B2/example-2
- source: US10353184B2
- example: Practical Example 2, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.192 to 25.233
- f_number: 1.48 to 2.94
- half_field_deg: 40.75 to 17.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging apparatus and camera". It has 11 elements and 10 aspheric surfaces. The focal length
is 9.192 to 25.233 mm at f/1.48 to 2.94, with a half field of 40.75 to 17.42 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d8 | d9 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.1916 | 1.47835 | 40.7514 | 1.2064 | 14.0381 | 9.4153 | 1.28 | 8.4534 | 1.2649 | 1.389714 |
| 2 | 15.2294 | 2.90263 | 27.4565 | 9.1203 | 8.0399 | 4.7055 | 1.06 | 9.3286 | 4.5656 | 1.420159 |
| 3 | 25.2334 | 2.93935 | 17.4227 | 20.6916 | 5.6507 | 1.04 | 1.06 | 11.9184 | 7.5743 | 1.392935 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.9677 | 3.5973 | 1.72916 / 54.7 | element 1 |
| 2 | -469.5243 | d2 | air |  |
| 3 | -68.7417 | 1 | 1.805 / 40.9 | element 2, asphere |
| 4 | 16.0573 | d4 | air | asphere |
| 5 | -10.6937 | 0.3 | 1.5168 / 64.2 | element 3 |
| 6 | 151.2506 | 0.005 | 1.56732 / 42.8 | element 4 |
| 7 | 151.2506 | 1.1209 | 2.00272 / 19.3 | element 5 |
| 8 | -35.7331 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 14.3992 | 5.6382 | 1.55332 / 71.5 | element 6, asphere |
| 11 | -21.8734 | 1.1537 | air | asphere |
| 12 | 12.402 | 3.705 | 1.437 / 95.1 | element 7 |
| 13 | -62.9664 | 0.5 | air |  |
| 14 | -490.5106 | 0.3 | 1.84666 / 23.8 | element 8 |
| 15 | 10.5205 | 1.6482 | air |  |
| 16 | 14.8968 | 1.9446 | 1.58575 / 59.5 | element 9, asphere |
| 17 | 78.4735 | d17 | air | asphere |
| 18 | 18.2354 | 2.7717 | 1.6355 / 23.9 | element 10, asphere |
| 19 | -313.0643 | d19 | air | asphere |
| 20 | 10.3679 | 0.58 | 1.6355 / 23.9 | element 11, asphere |
| 21 | 6.7288 | 1.9974 | air | asphere |
| 22 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.10992E-04 | -1.09076E-06 | 5.96665E-09 | -1.3066E-11 | 0 |
| 4 | -1.00747 | 1.28912E-04 | -3.94624E-07 | -6.87567E-09 | 6.27088E-11 | 0 |
| 10 | 0 | -4.67657E-05 | 1.01742E-07 | -2.51862E-09 | 3.20717E-12 | 0 |
| 11 | 0 | 8.54964E-05 | -7.75777E-08 | -1.81776E-09 | 7.63047E-12 | 0 |
| 16 | 0 | 5.89949E-05 | -4.47785E-07 | 1.82654E-08 | 0 | 0 |
| 17 | 0 | 4.44027E-05 | 1.55927E-07 | 3.00317E-08 | 0 | 0 |
| 18 | -0.0265366 | -7.82264E-05 | -8.63165E-07 | -1.30403E-08 | 8.88161E-11 | 4.02067E-19 |
| 19 | -48 | -6.58926E-05 | -1.39279E-06 | -1.87165E-09 | 2.66627E-11 | -1.3128E-20 |
| 20 | -19.0001 | -1.78892E-03 | 4.94312E-05 | -6.5424E-07 | 2.99304E-09 | -1.49374E-22 |
| 21 | -6.4294 | -1.64267E-03 | 5.04913E-05 | -6.96189E-07 | 3.17264E-09 | 5.1539E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.1916 | mm | 0.0368 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.3897 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.7514 deg, position 1 | 6.625 | mm | 0.133 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 15.2294 | mm | 0.0609 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.42014 | mm | 0.00761 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 27.4565 deg, position 2 | 7.37 | mm | 0.147 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 25.2334 | mm | 0.101 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.39289 | mm | 0.0126 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.4227 deg, position 3 | 7.764 | mm | 0.155 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
