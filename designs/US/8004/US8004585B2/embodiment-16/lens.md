# Zoom lens, 17 elements, 12.361 to 58.018 mm, f/3.51 to 5.78

- lens: US8004585B2/embodiment-16
- source: US8004585B2
- example: Embodiment 16, TABLE-US-00062 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.361 to 58.018
- f_number: 3.51 to 5.78
- half_field_deg: 44.63 to 10.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 17 elements and 5 aspheric surfaces. The focal length is 12.361
to 58.018 mm at f/3.51 to 5.78, with a half field of 44.63 to 10.53 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d15 | d20 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.3606 | 3.51495 | 44.6324 | 0.2654 | 12.2765 | 2.472 | 5.1115 | 14.96775 |
| 2 | 26.7881 | 4.68243 | 22.1606 | 12.349 | 5.4088 | 3.1413 | 1.784 | 26.135931 |
| 3 | 58.0176 | 5.78475 | 10.5327 | 24.4182 | 1.3371 | 3.1493 | 1.0894 | 39.067531 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 41.5834 | 3.9083 | 1.62299 / 58.1 | element 2 |
| 3 | 144.8492 | 0.1 | air |  |
| 4 | 37.0661 | 3.9265 | 1.72916 / 54.7 | element 3 |
| 5 | 141.9065 | d5 | air |  |
| 6 | 33.7587 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 8.4683 | 5.1985 | air |  |
| 8 | -20.5563 | 0.6 | 1.72916 / 54.7 | element 5 |
| 9 | 13.2252 | 0.01 | 1.56732 / 42.8 | element 6 |
| 10 | 13.2252 | 1.4702 | 1.94595 / 18 | element 7 |
| 11 | 21.7316 | 0.1 | air |  |
| 12 | 13.4908 | 1.9459 | 1.684 / 31.3 | element 8, asphere |
| 13 | 60.4879 | d13 | air |  |
| 14 | 46.4379 | 1.5753 | 1.68863 / 52.8 | element 9, asphere |
| 15 | -30.2808 | d15 | air | asphere |
| 16 | infinity | 1.5 | air | stop |
| 17 | 11.0799 | 4.9353 | 1.6173 / 50.7 | element 10 |
| 18 | -19.3576 | 0.01 | 1.56732 / 42.8 | element 11 |
| 19 | -19.3576 | 0.6 | 1.8061 / 33.3 | element 12 |
| 20 | 12.2742 | d20 | air |  |
| 21 | 15.1712 | 4.1175 | 1.6082 / 57.8 | element 13, asphere |
| 22 | -15.6891 | 0.1 | air | asphere |
| 23 | -101.9933 | 3.8136 | 1.48749 / 70.4 | element 14 |
| 24 | -8.9516 | 0.01 | 1.56732 / 42.8 | element 15 |
| 25 | -8.9516 | 0.7 | 1.8061 / 33.3 | element 16 |
| 26 | 19.6182 | 2.7237 | air |  |
| 27 | 34.1 | 2.8745 | 1.84666 / 23.8 | element 17 |
| 28 | -50.8828 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | -0.291122 | -4.87111E-05 | 3.58272E-07 | -3.9897E-08 | 8.17183E-10 | -7.54821E-12 |
| 14 | 0 | 1.14498E-04 | -5.87437E-06 | 5.18078E-07 | -5.23207E-09 | 0 |
| 15 | 0 | 1.17386E-04 | -4.48009E-06 | 4.23034E-07 | -2.80694E-09 | 0 |
| 21 | -0.126649 | -4.33738E-05 | 2.51212E-06 | -1.02847E-07 | 2.39403E-09 | -1.16446E-11 |
| 22 | -0.478064 | 4.82511E-06 | 2.51419E-06 | -9.22663E-08 | 1.63502E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.3606 | mm | 0.0494 | printed | TABLE-US-00062 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.96805 | mm | 0.0599 | printed | TABLE-US-00062 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.6324 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00062 or the text next to it |
| f_2 | focal length | position 2 | 26.7881 | mm | 0.107 | printed | TABLE-US-00062 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.13646 | mm | 0.105 | printed | TABLE-US-00062 or the text next to it |
| f_3 | focal length | position 3 | 58.0176 | mm | 0.232 | printed | TABLE-US-00062 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.06839 | mm | 0.156 | printed | TABLE-US-00062 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
