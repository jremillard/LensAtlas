# Miniature camera lens, 6 elements, 3.79 mm, f/2

- lens: US9268116B2/embodiment-4
- source: US9268116B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.79
- f_number: 2
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.79 mm at f/2, with a
half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.274 | air | stop |
| 2 | 1.615 | 0.575 | 1.565 / 58 | element 1, asphere |
| 3 | 14.803 | 0.096 | air | asphere |
| 4 | -4.194 | 0.23 | 1.634 / 23.8 | element 2, asphere |
| 5 | -100 | 0.256 | air | asphere |
| 6 | 2.592 | 0.245 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.29 | 0.277 | air | asphere |
| 8 | 8.593 | 0.354 | 1.544 / 55.9 | element 4, asphere |
| 9 | 6.812 | 0.237 | air | asphere |
| 10 | -10.727 | 0.585 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.145 | 0.152 | air | asphere |
| 12 | -41.781 | 0.66 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.224 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -9.876 | 2.8682E-01 | -3.7524E-01 | 5.0885E-01 | -5.0819E-01 | 3.0355E-01 | -1.07E-01 |
| 3 | -1 | -6.196E-02 | -6.6124E-02 | 2.8877E-01 | -6.0227E-01 | 5.5615E-01 | -2.0041E-01 |
| 4 | -0.18822 | 1.6341E-02 | 4.7673E-02 | 1.5195E-01 | -4.873E-01 | 5.6098E-01 | -2.0814E-01 |
| 5 | -13.24 | 3.08E-02 | 1.4122E-01 | -5.786E-02 | -1.3876E-01 | 2.7058E-01 | -9.8183E-02 |
| 6 | 2.4825 | -2.2217E-01 | 4.3136E-02 | -1.8227E-01 | 2.163E-01 | -2.1944E-01 | 1.2937E-01 |
| 7 | 2.6391 | -1.7218E-01 | 2.465E-03 | -3.552E-02 | 5.5357E-03 | -5.2411E-03 | 3.7677E-03 |
| 8 | 0 | -1.3247E-01 | -1.5267E-02 | 9.1366E-02 | -4.9318E-02 | -6.5058E-04 | 4.9024E-03 |
| 9 | -1 | -1.057E-01 | -5.8115E-02 | -3.3875E-02 | 5.8888E-02 | -7.4415E-03 | -2.2004E-03 |
| 10 | -28.451 | 9.7755E-02 | -5.7472E-03 | -1.4004E-01 | 1.2629E-01 | -4.6134E-02 | 6.2138E-03 |
| 11 | -5.1954 | -7.2992E-02 | 1.6648E-01 | -1.0147E-01 | 3.1356E-02 | -5.1244E-03 | 3.249E-04 |
| 12 | 0 | -1.1293E-01 | -5.8592E-04 | 2.6943E-02 | -8.1368E-03 | 7.1304E-04 | 8.0095E-07 |
| 13 | -6.8459 | -8.0499E-02 | 3.0927E-02 | -9.354E-03 | 1.7534E-03 | -1.9053E-04 | 9.2052E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.0152 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.16 | mm | 0.0253 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.91 | mm | 0.0553 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -50.59 | mm | 0.405 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -64.92 | mm | 0.519 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.31 | mm | 0.0185 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.21 | mm | 0.0177 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
