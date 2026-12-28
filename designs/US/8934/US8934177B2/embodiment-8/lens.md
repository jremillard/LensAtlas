# Zoom lens, 14 elements, 41.201 to 169.752 mm, f/4.12 to 5.77

- lens: US8934177B2/embodiment-8
- source: US8934177B2
- example: Embodiment 8, TABLE-US-00031 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41.201 to 169.752
- f_number: 4.12 to 5.77
- half_field_deg: 15.07 to 3.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Managment Co., Ltd from the patent "Zoom lens system,
interchangeable lens apparatus and camera system". It has 14 elements and 3 aspheric surfaces. The
focal length is 41.201 to 169.752 mm at f/4.12 to 5.77, with a half field of 15.07 to 3.57 degrees.
The table gives 3 positions.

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
| 1 | 41.2009 | 4.12045 | 15.0713 | 1.2771 | 29.0966 | 2.5752 | 22.8367 | 1.5 | 15.051297 |
| 2 | 83.6385 | 4.94434 | 7.2766 | 16.2363 | 14.1374 | 6.5702 | 16.3131 | 4.0286 | 15.050796 |
| 3 | 169.7522 | 5.7688 | 3.5687 | 29.2344 | 1.1393 | 2.6025 | 15.6434 | 8.666 | 15.04881 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.4676 | 4.1594 | 1.48749 / 70.4 | element 1 |
| 2 | -407.6453 | 0.15 | air |  |
| 3 | 38.2306 | 1 | 1.85026 / 32.3 | element 2 |
| 4 | 25.2051 | 5 | 1.497 / 81.6 | element 3 |
| 5 | 129.439 | d5 | air |  |
| 6 | 2778.0475 | 0.8 | 1.8061 / 33.3 | element 4 |
| 7 | 13.086 | 2.7552 | 1.94595 / 18 | element 5 |
| 8 | 25.6889 | 1.8307 | air |  |
| 9 | -42.5526 | 0.7 | 1.8042 / 46.5 | element 6 |
| 10 | 86.7089 | d10 | air |  |
| 11 | 17.8312 | 4.4636 | 1.73077 / 40.5 | element 7, asphere |
| 12 | -576.2803 | 1.5 | air | asphere |
| 13 | infinity | 1.8119 | air | stop |
| 14 | 47.0886 | 0.8 | 1.90366 / 31.3 | element 8 |
| 15 | 12.2952 | 3.2515 | 1.48749 / 70.4 | element 9 |
| 16 | 32.6625 | 1.6 | air |  |
| 17 | 21.112 | 4.7808 | 1.58913 / 61.3 | element 10, asphere |
| 18 | -20.4836 | 0.7 | 1.76182 / 26.6 | element 11 |
| 19 | -32.1052 | d19 | air |  |
| 20 | 41.2081 | 0.7 | 1.7725 / 49.6 | element 12 |
| 21 | 15.9664 | d21 | air |  |
| 22 | -25.7046 | 0.8 | 1.8042 / 46.5 | element 13 |
| 23 | 150.2981 | d23 | air |  |
| 24 | 48.8045 | 3.8602 | 1.84666 / 23.8 | element 14 |
| 25 | -62.3965 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.43612E-05 | -3.6248E-08 | -7.2357E-10 | -1.72076E-11 |
| 12 | 0 | 5.11168E-06 | 6.26978E-08 | -3.69572E-09 | 3.28797E-12 |
| 17 | 0 | -2.56446E-05 | 1.59804E-07 | -6.31554E-09 | 6.06385E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.2009 | mm | 0.165 | printed | TABLE-US-00031 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.05 | mm | 0.0602 | printed | TABLE-US-00031 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.0713 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00031 or the text next to it |
| f_2 | focal length | position 2 | 83.6385 | mm | 0.335 | printed | TABLE-US-00031 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.05 | mm | 0.0602 | printed | TABLE-US-00031 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.2766 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00031 or the text next to it |
| f_3 | focal length | position 3 | 169.7522 | mm | 0.679 | printed | TABLE-US-00031 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.05 | mm | 0.0849 | printed | TABLE-US-00031 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.5687 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
