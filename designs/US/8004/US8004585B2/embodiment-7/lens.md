# Zoom lens, 16 elements, 14.48 to 144.994 mm, f/4.11 to 6.29

- lens: US8004585B2/embodiment-7
- source: US8004585B2
- example: Embodiment 7, TABLE-US-00026 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.48 to 144.994
- f_number: 4.11 to 6.29
- half_field_deg: 40.34 to 4.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 16 elements and 3 aspheric surfaces. The focal length is 14.48
to 144.994 mm at f/4.11 to 6.29, with a half field of 40.34 to 4.28 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d22 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.4802 | 4.10714 | 40.335 | 0.3 | 5.0309 | 20.1091 | 6.9627 | 16.867624 |
| 2 | 47.0012 | 6.08617 | 13.0043 | 28.6184 | 4.6988 | 8.5806 | 3.2088 | 34.716186 |
| 3 | 144.9939 | 6.2929 | 4.2787 | 53.5827 | 7.5 | 2 | 2 | 47.673194 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.1826 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 59.2204 | 5.6462 | 1.497 / 81.6 | element 2 |
| 3 | 623.988 | 0.2 | air |  |
| 4 | 64.7463 | 4.1106 | 1.72916 / 54.7 | element 3 |
| 5 | 257.0463 | d5 | air |  |
| 6 | 44.954 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 14.8947 | 6.1171 | air |  |
| 8 | -65.215 | 0.8 | 1.83481 / 42.7 | element 5 |
| 9 | 79.2734 | 0.3 | air |  |
| 10 | 27.3766 | 2.6615 | 1.92286 / 18.9 | element 6 |
| 11 | 975.1522 | d11 | air |  |
| 12 | -25.9902 | 0.7 | 1.83481 / 42.7 | element 7 |
| 13 | 25.7282 | 0.3 | air |  |
| 14 | 24.6435 | 1.5896 | 1.84666 / 23.8 | element 8 |
| 15 | 83.0174 | d15 | air |  |
| 16 | infinity | 1.17 | air | stop |
| 17 | 27.0909 | 1.7434 | 1.62299 / 58.1 | element 9 |
| 18 | -241.4876 | 0.3 | air |  |
| 19 | 12.9358 | 1.9384 | 1.48749 / 70.4 | element 10, asphere |
| 20 | 33.4651 | 0.3 | air |  |
| 21 | 28.9495 | 0.7 | 1.834 / 37.3 | element 11 |
| 22 | 14.5137 | d22 | air |  |
| 23 | 13.4695 | 3.8284 | 1.84666 / 23.8 | element 12 |
| 24 | 8.754 | 3.6716 | 1.5176 / 63.5 | element 13 |
| 25 | -42.5494 | 1 | air | asphere |
| 26 | -113.2454 | 0.7 | 1.84666 / 23.8 | element 14 |
| 27 | 37.3111 | 5.9616 | air |  |
| 28 | 27.6141 | 4.0048 | 1.68893 / 31.1 | element 15, asphere |
| 29 | -18.3735 | 1.6542 | air |  |
| 30 | -12.3547 | 0.7 | 1.83481 / 42.7 | element 16 |
| 31 | -66.8877 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | -2.54373E-05 | -4.36871E-09 | -1.59208E-09 | 0 |
| 25 | 0 | 5.90621E-05 | 1.10756E-07 | -7.79429E-09 | 8.72488E-11 |
| 28 | 0 | 2.57689E-05 | 8.95676E-08 | 8.00095E-10 | 2.23671E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4802 | mm | 0.0579 | printed | TABLE-US-00026 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.86766 | mm | 0.0675 | printed | TABLE-US-00026 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.335 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00026 or the text next to it |
| f_2 | focal length | position 2 | 47.0012 | mm | 0.188 | printed | TABLE-US-00026 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.7164 | mm | 0.139 | printed | TABLE-US-00026 or the text next to it |
| f_3 | focal length | position 3 | 144.9939 | mm | 0.58 | printed | TABLE-US-00026 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 47.67448 | mm | 0.191 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
