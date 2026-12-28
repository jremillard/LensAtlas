# Zoom lens, 11 elements, 5.176 to 38.975 mm, f/3.42 to 6.13

- lens: US8665532B2/embodiment-2
- source: US8665532B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.176 to 38.975
- f_number: 3.42 to 6.13
- half_field_deg: 39.82 to 5.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 5 aspheric surfaces. The focal length is 5.176 to 38.975 mm at f/3.42 to
6.13, with a half field of 39.82 to 5.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1761 | 3.42225 | 39.8157 | 0.3 | 15.0185 | 5.6821 | 2.2253 | 0.592314 |
| 2 | 14.2159 | 4.40672 | 15.4979 | 7.0803 | 5.067 | 6.9912 | 5.5454 | 0.570417 |
| 3 | 38.975 | 6.12803 | 5.6032 | 13.4662 | 0.603 | 16.066 | 3.0414 | 0.495623 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.2952 | 0.5 | 1.92286 / 20.9 | element 1 |
| 2 | 10.7789 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 10.7789 | 3.068 | 1.70154 / 41.1 | element 3 |
| 4 | 148.3706 | d4 | air |  |
| 5 | 115.9612 | 0.3 | 1.8047 / 41 | element 4 |
| 6 | 5.3921 | 2.7939 | air | asphere |
| 7 | -22.0153 | 0.4 | 1.72916 / 54.7 | element 5 |
| 8 | 25.4445 | 0.15 | air |  |
| 9 | 11.5411 | 1.0355 | 2.00272 / 19.3 | element 6 |
| 10 | 39.1958 | d10 | air |  |
| 11 | infinity | 0.625 | air | stop |
| 12 | 5.0716 | 2.4607 | 1.51845 / 70 | element 7, asphere |
| 13 | -23.1974 | 0.15 | air | asphere |
| 14 | 4.9854 | 1.7446 | 1.6727 / 32.2 | element 8 |
| 15 | -19.3598 | 0.01 | 1.56732 / 42.8 | element 9 |
| 16 | -19.3598 | 0.3 | 1.84666 / 23.8 | element 10 |
| 17 | 3.7146 | d17 | air |  |
| 18 | 10.6451 | 1.5524 | 1.52996 / 55.8 | element 11, asphere |
| 19 | 70.9917 | d19 | air | asphere |
| 20 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | 6.25974E-05 | -3.75623E-05 | 6.18415E-06 | -5.10504E-07 | 2.05297E-08 | -3.3433E-10 |
| 12 | 1.20353 | -8.04162E-04 | -6.13735E-05 | 3.71526E-05 | -1.30145E-05 | 2.02836E-06 | -1.21635E-07 |
| 13 | 0 | 1.82446E-03 | 7.17589E-05 | 5.0092E-05 | -1.70199E-05 | 3.15885E-06 | -1.96339E-07 |
| 18 | 0 | -4.13378E-04 | -4.29362E-05 | 2.54503E-06 | 1.47825E-07 | -2.99676E-08 | 8.23331E-10 |
| 19 | 0 | -4.80811E-04 | -5.88279E-05 | 4.96823E-06 | -1.11215E-07 | -1.58118E-08 | 5.54189E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1761 | mm | 0.0207 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5924 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.8157 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 14.2159 | mm | 0.0569 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.57053 | mm | 0.00711 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.4979 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 38.975 | mm | 0.156 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.49552 | mm | 0.0195 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.6032 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
