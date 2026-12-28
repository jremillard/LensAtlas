# Zoom lens, 14 elements, 4.45 to 65.447 mm, f/3.44 to 6.14

- lens: US8576492B2/embodiment-4
- source: US8576492B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.45 to 65.447
- f_number: 3.44 to 6.14
- half_field_deg: 44.85 to 3.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 14 elements and 6 aspheric surfaces. The focal length is 4.45 to 65.447 mm at f/3.44 to 6.14,
with a half field of 44.85 to 3.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d21 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.4497 | 3.44057 | 44.8465 | 0.3 | 17.5156 | 2.9673 | 3.4442 | 0.48583 |
| 2 | 17.0715 | 4.93618 | 12.6355 | 11.8239 | 5.7604 | 9.6372 | 2.6568 | 0.516928 |
| 3 | 65.4465 | 6.13742 | 3.353 | 23.0982 | 0.8791 | 11.7242 | 5.0262 | 0.456592 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.1096 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 25.3526 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 25.3526 | 2.7899 | 1.497 / 81.6 | element 3 |
| 4 | -642.1517 | 0.15 | air |  |
| 5 | 24.043 | 1.8212 | 1.618 / 63.4 | element 4 |
| 6 | 73.3563 | d6 | air |  |
| 7 | 77.5387 | 0.3 | 1.8047 / 41 | element 5, asphere |
| 8 | 5.1233 | 3.4669 | air | asphere |
| 9 | -8.1346 | 0.3 | 1.7725 / 49.6 | element 6 |
| 10 | -131.3037 | 0.3671 | air |  |
| 11 | 31.3514 | 1.0979 | 1.94595 / 18 | element 7 |
| 12 | -31.3514 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | 5.9489 | 2.0324 | 1.58332 / 59.1 | element 8, asphere |
| 15 | -17.8073 | 0.7 | air | asphere |
| 16 | 9.2687 | 1.3979 | 1.5168 / 64.2 | element 9 |
| 17 | -68.2166 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | -68.2166 | 0.3 | 1.90366 / 31.3 | element 11 |
| 19 | 4.9014 | 0.3562 | air |  |
| 20 | 8.2782 | 1.2148 | 1.5431 / 56 | element 12 |
| 21 | -22.9551 | d21 | air |  |
| 22 | 86.7629 | 0.3 | 1.83481 / 42.7 | element 13 |
| 23 | 9.621 | d23 | air |  |
| 24 | 8.239 | 2.3656 | 1.5431 / 56 | element 14, asphere |
| 25 | -166.6667 | 2.9725 | air | asphere |
| 26 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0 | -2.43832E-04 | 3.09032E-05 | -9.76061E-07 | 9.97676E-09 | 0 | 0 | 0 |
| 8 | 0 | -4.35886E-04 | -1.88562E-05 | 7.93244E-06 | -5.17166E-07 | 1.49341E-08 | -2.91643E-12 | -9.80475E-12 |
| 14 | 0 | -6.32762E-04 | 7.96501E-07 | -6.15899E-06 | 7.67277E-07 | -5.16774E-08 | 0 | 0 |
| 15 | 0 | 1.12134E-04 | -1.00326E-05 | -8.86762E-07 | -4.22673E-10 | -1.3889E-08 | 0 | 0 |
| 24 | 0 | -3.87357E-04 | 3.77291E-05 | -3.04711E-06 | 1.13074E-07 | -2.82329E-09 | 0 | 0 |
| 25 | 0 | -2.37072E-04 | 2.09946E-05 | -1.36284E-06 | -7.22202E-09 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4497 | mm | 0.0178 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.48583 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.8465 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 17.0715 | mm | 0.0683 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.51702 | mm | 0.00854 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.6355 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 65.4465 | mm | 0.262 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.45765 | mm | 0.0327 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.353 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
