# Zoom lens, 19 elements, 72 to 194 mm, f/2.9

- lens: US11899189B2/example-3
- source: US11899189B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 194
- f_number: 2.9
- half_field_deg: 16.78 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
device, and method for manufacturing variable magnification optical system". It has 19 elements and
one aspheric surface. The focal length is 72 to 194 mm at f/2.9, with a half field of 16.78 to 6.17
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d25 | d36 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72 | 2.9 | 16.78 | 1.5 | 56.704 | 13.716 | 2 | 53.827673 |
| 2 | 135 | 2.9 | 8.87 | 37.556 | 20.648 | 11.844 | 3.872 | 53.828546 |
| 3 | 194 | 2.9 | 6.17 | 56.704 | 1.5 | 13.716 | 2 | 53.829169 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 167.356 | 2.8 | 1.953747 / 32.32 | element 1 |
| 2 | 93.018 | 7.924 | 1.49782 / 82.57 | element 2 |
| 3 | 1434.067 | 0.2 | air |  |
| 4 | 104.275 | 7.345 | 1.59319 / 67.9 | element 3 |
| 5 | -12156.219 | d5 | air |  |
| 6 | 60.998 | 2.4 | 1.762 / 40.11 | element 4 |
| 7 | 33.455 | 6.781 | air |  |
| 8 | -170.774 | 1.8 | 1.49782 / 82.57 | element 5 |
| 9 | 81.934 | 0.1 | air |  |
| 10 | 47.36 | 4.035 | 1.846663 / 23.78 | element 6 |
| 11 | 111.622 | 12.34 | air |  |
| 12 | -65.553 | 1.8 | 1.59319 / 67.9 | element 7 |
| 13 | -1952.577 | d13 | air |  |
| 14 | infinity | 2.5 | air | stop |
| 15 | 123.03 | 3.035 | 1.7725 / 49.62 | element 8, asphere |
| 16 | 2330.078 | 0.1 | air |  |
| 17 | 51.25 | 6.876 | 1.49782 / 82.57 | element 9 |
| 18 | -259.509 | 3.112 | air |  |
| 19 | 55.078 | 2.4 | 1.72825 / 28.38 | element 10 |
| 20 | 36.743 | d20 | air |  |
| 21 | 67.767 | 6.37 | 1.49782 / 82.57 | element 11 |
| 22 | -51.825 | 1.8 | 1.64769 / 33.72 | element 12 |
| 23 | -532.68 | 0.1 | air |  |
| 24 | 79.662 | 3.972 | 1.618 / 63.34 | element 13 |
| 25 | -166.555 | d25 | air |  |
| 26 | 49.657 | 1.8 | 1.90366 / 31.27 | element 14 |
| 27 | 30.96 | 5.571 | air |  |
| 28 | 160.283 | 4 | 1.846663 / 23.78 | element 15 |
| 29 | -52.297 | 1.5 | 1.744 / 44.8 | element 16 |
| 30 | 35.836 | 6.845 | air |  |
| 31 | -74.563 | 1.5 | 1.60342 / 38.03 | element 17 |
| 32 | 108.157 | 4.512 | air |  |
| 33 | -15102.398 | 3.13 | 1.816 / 46.59 | element 18 |
| 34 | -89.747 | 0.2 | air |  |
| 35 | 50.592 | 4.745 | 1.59319 / 67.9 | element 19 |
| 36 | 1672.813 | d36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 15 | 0 | -1.2698E-06 | -9.34669E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 54 | mm | 0.216 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.78 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54 | mm | 0.216 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.87 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54 | mm | 0.216 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.17 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
