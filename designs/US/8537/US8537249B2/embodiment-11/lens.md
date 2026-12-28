# Zoom lens, 14 elements, 46.35 to 169.751 mm, f/4.12 to 5.77

- lens: US8537249B2/embodiment-11
- source: US8537249B2
- example: Embodiment 11, TABLE-US-00041 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46.35 to 169.751
- f_number: 4.12 to 5.77
- half_field_deg: 13.28 to 3.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 14 elements and 3 aspheric surfaces. The focal length is 46.35
to 169.751 mm at f/4.12 to 5.77, with a half field of 13.28 to 3.57 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 46.3497 | 4.12039 | 13.2846 | 1.314 | 26.9275 | 2.8399 | 22.5378 | 2.0899 | 15.049679 |
| 2 | 88.7127 | 4.94435 | 6.8431 | 15.0273 | 13.2142 | 6.5131 | 15.8042 | 5.1503 | 15.04921 |
| 3 | 169.7506 | 5.7688 | 3.5702 | 27.2023 | 1.0393 | 2.6 | 16.1489 | 8.7188 | 15.047798 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.224 | 4.1625 | 1.48749 / 70.4 | element 1 |
| 2 | -320.5703 | 0.15 | air |  |
| 3 | 36.8024 | 1 | 1.85026 / 32.3 | element 2 |
| 4 | 24.5963 | 5 | 1.497 / 81.6 | element 3 |
| 5 | 113.6485 | d5 | air |  |
| 6 | 204.9789 | 0.8 | 1.8061 / 33.3 | element 4 |
| 7 | 13.0819 | 2.5308 | 1.94595 / 18 | element 5 |
| 8 | 24.3672 | 1.8068 | air |  |
| 9 | -39.5675 | 0.7 | 1.8042 / 46.5 | element 6 |
| 10 | 91.0487 | d10 | air |  |
| 11 | 17.8147 | 4.8376 | 1.73077 / 40.5 | element 7, asphere |
| 12 | -238.6934 | 1.5735 | air | asphere |
| 13 | infinity | 1.5 | air | stop |
| 14 | 53.3719 | 0.8 | 1.90366 / 31.3 | element 8 |
| 15 | 12.3654 | 3.6759 | 1.48749 / 70.4 | element 9 |
| 16 | 39.6483 | 1.6 | air |  |
| 17 | 21.9977 | 4.876 | 1.58913 / 61.3 | element 10, asphere |
| 18 | -21.4614 | 0.7 | 1.76182 / 26.6 | element 11 |
| 19 | -34.4576 | d19 | air |  |
| 20 | 38.4534 | 0.7 | 1.7725 / 49.6 | element 12 |
| 21 | 15.2648 | d21 | air |  |
| 22 | -24.2069 | 0.8 | 1.8042 / 46.5 | element 13 |
| 23 | 137.2031 | d23 | air |  |
| 24 | 54.8189 | 4.0266 | 1.84666 / 23.8 | element 14 |
| 25 | -50.7394 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.65606E-05 | 2.96094E-09 | -5.51539E-10 | -1.23508E-11 |
| 12 | 0 | 3.95684E-06 | 1.17275E-07 | -3.1082E-09 | 3.06075E-12 |
| 17 | 0 | -2.21444E-05 | 1.3606E-07 | -4.73887E-09 | 4.21207E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.3497 | mm | 0.185 | printed | TABLE-US-00041 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.05095 | mm | 0.0602 | printed | TABLE-US-00041 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.2846 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00041 or the text next to it |
| f_2 | focal length | position 2 | 88.7127 | mm | 0.355 | printed | TABLE-US-00041 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.05119 | mm | 0.0602 | printed | TABLE-US-00041 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.8431 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00041 or the text next to it |
| f_3 | focal length | position 3 | 169.7506 | mm | 0.679 | printed | TABLE-US-00041 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.05183 | mm | 0.0849 | printed | TABLE-US-00041 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.5702 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00041 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
