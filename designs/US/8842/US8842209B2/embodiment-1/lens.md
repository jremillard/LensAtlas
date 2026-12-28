# Zoom lens, 14 elements, 12.421 to 96.499 mm, f/4.15 to 5.8

- lens: US8842209B2/embodiment-1
- source: US8842209B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.421 to 96.499
- f_number: 4.15 to 5.8
- half_field_deg: 42.3 to 6.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 14 elements and 9 aspheric surfaces. The focal length is 12.421
to 96.499 mm at f/4.15 to 5.8, with a half field of 42.3 to 6.25 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d3 | d10 | d13 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 12.4205 | 4.1501 | 42.2965 | 0.7 | 25.9181 | 15.2606 | 1.6 | 4.3543 | 17.965095 |
| 2 | 34.6206 | 5.09854 | 17.3197 | 14.3566 | 12.2616 | 5.6812 | 4.2861 | 11.2475 | 18.052751 |
| 3 | 96.4995 | 5.80121 | 6.2524 | 25.6118 | 1 | 0.7 | 9.376 | 11.1452 | 17.935606 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.9845 | 1.5 | 1.94595 / 18 | element 1 |
| 2 | 29.3475 | 7.5176 | 1.772 / 50 | element 2 |
| 3 | 432.8037 | d3 | air | asphere |
| 4 | -201.2953 | 0.1 | 1.51358 / 51.6 | element 3, asphere |
| 5 | 2129.9105 | 1 | 1.91082 / 35.2 | element 4 |
| 6 | 11.9214 | 5.5003 | air |  |
| 7 | -40.8276 | 0.6 | 1.883 / 40.8 | element 5 |
| 8 | 44.1484 | 0.2 | air |  |
| 9 | 28.0636 | 2.5734 | 1.95906 / 17.5 | element 6 |
| 10 | -422.15 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 91.1468 | 0.8844 | 1.92286 / 20.9 | element 7 |
| 13 | 563.0983 | d13 | air |  |
| 14 | 11.6068 | 5.2945 | 1.51845 / 70 | element 8, asphere |
| 15 | -30.9772 | 0.2 | air | asphere |
| 16 | 33.2748 | 2.25 | 1.5168 / 64.2 | element 9 |
| 17 | -65.212 | 0.55 | 2.001 / 29.1 | element 10 |
| 18 | 13.5166 | 1.3 | air |  |
| 19 | 16.5144 | 3.7212 | 1.58913 / 61.3 | element 11, asphere |
| 20 | -25.6409 | d20 | air | asphere |
| 21 | -1172.6529 | 2.5649 | 1.92286 / 20.9 | element 12 |
| 22 | -16.3785 | 0.8 | 1.88202 / 37.2 | element 13 |
| 23 | 17.3715 | d23 | air | asphere |
| 24 | 96.7798 | 2.6104 | 1.51845 / 70 | element 14, asphere |
| 25 | -49.7721 | d25 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.19054E-06 | -2.57541E-10 | -4.29119E-13 | 7.51529E-16 |
| 4 | 0 | 2.64437E-05 | -9.93943E-08 | 4.24958E-10 | -1.05309E-12 |
| 14 | 0 | -5.97262E-05 | -8.51313E-08 | -2.68017E-09 | 8.10554E-12 |
| 15 | 0 | 9.63105E-06 | 8.41305E-07 | -9.97338E-09 | 5.51882E-11 |
| 19 | 0 | -1.05096E-04 | 5.66408E-09 | 2.63329E-08 | -3.91149E-13 |
| 20 | 0 | -3.34994E-05 | -1.10627E-07 | 2.33207E-08 | 1.24605E-10 |
| 23 | 0 | 3.28246E-05 | 2.04303E-07 | -1.89756E-08 | 2.73388E-10 |
| 24 | 0 | -9.43777E-06 | -1.24057E-07 | 8.68159E-09 | -6.86225E-11 |
| 25 | 0 | -2.64187E-05 | -4.06586E-07 | 1.17456E-08 | -8.00712E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4205 | mm | 0.0497 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.2965 deg, position 1 | 10 | mm | 0.2 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 34.6206 | mm | 0.138 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.3197 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 96.4995 | mm | 0.386 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 18 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.2524 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
