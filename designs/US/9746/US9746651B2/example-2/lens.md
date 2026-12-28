# Zoom lens, 18 elements, 1 to 35.998 mm, f/1.6 to 4.7

- lens: US9746651B2/example-2
- source: US9746651B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 35.998
- f_number: 1.6 to 4.7
- half_field_deg: 34.6 to 1.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system and camera system". It has 18 elements and 6 aspheric surfaces. The focal length is 1 to
35.998 mm at f/1.6 to 4.7, with a half field of 34.6 to 1.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d19 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.60055 | 34.598 | 0.108 | 5.5669 | 2.3532 | 0.3389 | 0.4925 |
| 2 | 5.9997 | 3.603 | 6.5771 | 3.7365 | 1.9383 | 0.8024 | 1.3393 | 1.043 |
| 3 | 35.9983 | 4.70479 | 1.1156 | 5.5587 | 0.1162 | 0.2325 | 0.3091 | 2.6431 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.5711 | 0.3488 | 1.80518 / 25.5 | element 1 |
| 2 | 9.0669 | 0.0023 | 1.56732 / 42.8 | element 2 |
| 3 | 9.0669 | 1.4363 | 1.437 / 95.1 | element 3 |
| 4 | -86.472 | 0.0465 | air |  |
| 5 | 9.0345 | 0.8961 | 1.497 / 81.6 | element 4 |
| 6 | 43.7567 | 0.0465 | air |  |
| 7 | 6.5667 | 0.8937 | 1.59282 / 68.6 | element 5 |
| 8 | 17.008 | d8 | air |  |
| 9 | 10.1509 | 0.1628 | 2.001 / 29.1 | element 6 |
| 10 | 1.7995 | 0.885 | air |  |
| 11 | -2.8157 | 0.1395 | 1.88202 / 37.2 | element 7, asphere |
| 12 | 7.6219 | 0.0233 | air | asphere |
| 13 | 2.7026 | 0.8383 | 1.95906 / 17.5 | element 8 |
| 14 | -3.255 | 0.0023 | 1.56732 / 42.8 | element 9 |
| 15 | -3.255 | 0.1163 | 2.001 / 29.1 | element 10 |
| 16 | 5.1493 | d16 | air |  |
| 17 | 3.0784 | 0.4756 | 1.59201 / 67 | element 11, asphere |
| 18 | 8.2061 | 0.3687 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 2.0354 | 0.8372 | 1.55332 / 71.7 | element 12 |
| 21 | 11.7932 | 0.0465 | air | asphere |
| 22 | 2.5086 | 0.1244 | 2.001 / 29.1 | element 13 |
| 23 | 1.3931 | 0.0023 | 1.56732 / 42.8 | element 14 |
| 24 | 1.3931 | 0.9485 | 1.497 / 81.6 | element 15 |
| 25 | 5.4121 | 0.1356 | air |  |
| 26 | 3.6681 | 0.3379 | 1.5176 / 63.5 | element 16, asphere |
| 27 | -17.6674 | d27 | air | asphere |
| 28 | 9.7575 | 0.1163 | 1.8042 / 46.5 | element 17 |
| 29 | 1.814 | d29 | air |  |
| 30 | 8.0822 | 0.2943 | 1.64769 / 33.8 | element 18 |
| 31 | -6.5397 | 0.2325 | air |  |
| 32 | infinity | 0.3488 | 1.5168 / 64.2 |  |
| 33 | infinity | 0.9281 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 5.50611E-02 | -2.06976E-02 | 4.42094E-03 |
| 12 | 0 | 6.23395E-02 | -2.40079E-02 | 7.24415E-03 |
| 17 | 0 | -3.9244E-03 | -8.27527E-05 | -2.36362E-05 |
| 21 | 0 | 1.48995E-02 | -1.13438E-03 | 1.40729E-04 |
| 26 | 0 | -1.00576E-02 | -3.04374E-02 | -8.77072E-03 |
| 27 | 0 | 4.42561E-03 | -3.2199E-02 | -1.17694E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.598 deg, position 1 | 0.7174 | mm | 0.0143 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 5.9997 | mm | 0.024 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.5771 deg, position 2 | 0.7174 | mm | 0.0143 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 35.9983 | mm | 0.144 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.1156 deg, position 3 | 0.7174 | mm | 0.0143 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
