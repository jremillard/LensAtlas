# Zoom lens, 11 elements, 5.174 to 38.986 mm, f/3.33 to 6.13

- lens: US8665532B2/embodiment-6
- source: US8665532B2
- example: Embodiment 6, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.174 to 38.986
- f_number: 3.33 to 6.13
- half_field_deg: 39.7 to 5.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 6 aspheric surfaces. The focal length is 5.174 to 38.986 mm at f/3.33 to
6.13, with a half field of 39.7 to 5.6 degrees. The table gives 3 positions.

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
| 1 | 5.1741 | 3.33258 | 39.6961 | 0.3 | 13.981 | 5.5392 | 2.5583 | 0.590763 |
| 2 | 14.2159 | 4.48231 | 15.5061 | 7.1473 | 4.6401 | 8.3586 | 5.2807 | 0.572661 |
| 3 | 38.9864 | 6.12929 | 5.6014 | 14.5962 | 0.4013 | 17.0324 | 3.465 | 0.544231 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.8352 | 0.5 | 1.92286 / 20.9 | element 1 |
| 2 | 11.7716 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 11.7716 | 3.2132 | 1.70154 / 41.1 | element 3 |
| 4 | 199.6983 | d4 | air |  |
| 5 | 199.4225 | 0.3 | 1.8047 / 41 | element 4, asphere |
| 6 | 5.5661 | 2.8128 | air | asphere |
| 7 | -13.7153 | 0.4 | 1.7725 / 49.6 | element 5 |
| 8 | 316.8819 | 0.15 | air |  |
| 9 | 15.1361 | 0.9545 | 1.94595 / 18 | element 6 |
| 10 | 157.5211 | d10 | air |  |
| 11 | infinity | 0.625 | air | stop |
| 12 | 5.8979 | 2.4382 | 1.5441 / 56.1 | element 7, asphere |
| 13 | -12.1047 | 0.15 | air | asphere |
| 14 | 5.1434 | 1.653 | 1.6968 / 55.5 | element 8 |
| 15 | -16.9717 | 0.01 | 1.56732 / 42.8 | element 9 |
| 16 | -16.9717 | 0.3 | 1.90366 / 31.3 | element 10 |
| 17 | 3.7779 | d17 | air |  |
| 18 | 8.4524 | 1.6188 | 1.51443 / 63.3 | element 11, asphere |
| 19 | 27.615 | d19 | air | asphere |
| 20 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 1.77604E-04 | -2.20211E-06 | 3.36483E-09 | 0 | 0 |
| 6 | 0 | 1.31794E-04 | -6.16913E-06 | 2.36041E-06 | -1.29947E-07 | 2.81369E-09 |
| 12 | 0 | -4.54176E-04 | -1.76469E-05 | 4.29393E-06 | -3.41897E-07 | 0 |
| 13 | 0 | 4.45972E-04 | -3.07567E-06 | 1.99978E-06 | -1.30307E-07 | 0 |
| 18 | 0 | -2.37774E-04 | 1.14625E-05 | -6.99293E-07 | 2.36503E-08 | -1.02186E-09 |
| 19 | 0 | -1.20609E-04 | -1.09827E-06 | 3.03996E-07 | -3.01827E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1741 | mm | 0.0207 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59064 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.6961 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 14.2159 | mm | 0.0569 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.57242 | mm | 0.00711 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.5061 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 38.9864 | mm | 0.156 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5436 | mm | 0.0195 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.6014 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
