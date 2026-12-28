# Zoom lens, 11 elements, 5.173 to 38.992 mm, f/3.37 to 6.13

- lens: US8665532B2/embodiment-5
- source: US8665532B2
- example: Embodiment 5, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.173 to 38.992
- f_number: 3.37 to 6.13
- half_field_deg: 39.69 to 5.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 6 aspheric surfaces. The focal length is 5.173 to 38.992 mm at f/3.37 to
6.13, with a half field of 39.69 to 5.6 degrees. The table gives 3 positions.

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
| 1 | 5.1735 | 3.36744 | 39.6852 | 0.3 | 13.8831 | 5.5291 | 2.5988 | 0.594629 |
| 2 | 14.214 | 4.49445 | 15.4779 | 7.1102 | 4.5255 | 8.087 | 5.5639 | 0.571636 |
| 3 | 38.9916 | 6.13224 | 5.6005 | 14.5074 | 0.3909 | 16.8559 | 3.6714 | 0.536145 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.3005 | 0.5 | 2.00272 / 19.3 | element 1 |
| 2 | 11.7297 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 11.7297 | 3.142 | 1.72342 / 38 | element 3 |
| 4 | 160.6645 | d4 | air |  |
| 5 | 167.243 | 0.3 | 1.8047 / 41 | element 4, asphere |
| 6 | 5.5292 | 2.8001 | air | asphere |
| 7 | -13.2031 | 0.4 | 1.788 / 47.5 | element 5 |
| 8 | 3719.235 | 0.1858 | air |  |
| 9 | 15.7625 | 0.9389 | 1.94595 / 18 | element 6 |
| 10 | 241.0226 | d10 | air |  |
| 11 | infinity | 0.625 | air | stop |
| 12 | 6.0442 | 2.4289 | 1.52996 / 55.8 | element 7, asphere |
| 13 | -12.2088 | 0.15 | air | asphere |
| 14 | 5.0067 | 1.7313 | 1.6968 / 55.5 | element 8 |
| 15 | -18.1983 | 0.01 | 1.56732 / 42.8 | element 9 |
| 16 | -18.1983 | 0.3 | 1.90366 / 31.3 | element 10 |
| 17 | 3.7865 | d17 | air |  |
| 18 | 8.986 | 1.654 | 1.51845 / 70 | element 11, asphere |
| 19 | 37.4896 | d19 | air | asphere |
| 20 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 1.7078E-04 | -1.75666E-06 | -3.38736E-09 | 0 | 0 |
| 6 | 0 | 1.17656E-04 | -6.52089E-06 | 2.4815E-06 | -1.34835E-07 | 3.01206E-09 |
| 12 | 0 | -3.16945E-04 | -7.49065E-06 | 4.47061E-06 | -3.13132E-07 | 0 |
| 13 | 0 | 5.47088E-04 | 6.18643E-06 | 2.37386E-06 | -9.42368E-08 | 0 |
| 18 | 0 | -3.91662E-04 | 2.92529E-05 | -1.7621E-06 | 5.43748E-08 | -1.45926E-09 |
| 19 | 0 | -2.94164E-04 | 1.58489E-05 | -4.20391E-07 | -2.0648E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1735 | mm | 0.0207 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59451 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.6852 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 14.214 | mm | 0.0569 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.57147 | mm | 0.00711 | printed | TABLE-US-00014 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.4779 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 38.9916 | mm | 0.156 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53621 | mm | 0.0195 | printed | TABLE-US-00014 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.6005 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
