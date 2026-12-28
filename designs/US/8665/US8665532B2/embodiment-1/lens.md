# Zoom lens, 11 elements, 5.175 to 38.998 mm, f/3.37 to 6.13

- lens: US8665532B2/embodiment-1
- source: US8665532B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.175 to 38.998
- f_number: 3.37 to 6.13
- half_field_deg: 39.68 to 5.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 6 aspheric surfaces. The focal length is 5.175 to 38.998 mm at f/3.37 to
6.13, with a half field of 39.68 to 5.6 degrees. The table gives 3 positions.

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
| 1 | 5.1747 | 3.37355 | 39.679 | 0.3 | 13.7483 | 5.4473 | 2.3498 | 0.585087 |
| 2 | 14.2138 | 4.4777 | 15.4588 | 7.1634 | 4.4348 | 7.3188 | 5.6375 | 0.564914 |
| 3 | 38.9984 | 6.1323 | 5.5991 | 14.5565 | 0.3887 | 16.0334 | 3.5907 | 0.536839 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.5664 | 0.5 | 2.00272 / 19.3 | element 1 |
| 2 | 11.9493 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 11.9493 | 3.1261 | 1.72342 / 38 | element 3 |
| 4 | 178.3498 | d4 | air |  |
| 5 | 167.2446 | 0.3 | 1.8047 / 41 | element 4, asphere |
| 6 | 5.6248 | 2.7826 | air | asphere |
| 7 | -13.1719 | 0.4 | 1.7725 / 49.6 | element 5 |
| 8 | 144.9774 | 0.15 | air |  |
| 9 | 14.9494 | 0.9549 | 1.94595 / 18 | element 6 |
| 10 | 191.9084 | d10 | air |  |
| 11 | infinity | 0.625 | air | stop |
| 12 | 5.5595 | 2.277 | 1.51776 / 69.9 | element 7, asphere |
| 13 | -13.0871 | 0.15 | air | asphere |
| 14 | 5.454 | 1.9451 | 1.6968 / 55.5 | element 8 |
| 15 | -42.8344 | 0.01 | 1.56732 / 42.8 | element 9 |
| 16 | -42.8344 | 0.3 | 1.90366 / 31.3 | element 10 |
| 17 | 3.836 | d17 | air |  |
| 18 | 9.2504 | 1.5301 | 1.5441 / 56.1 | element 11, asphere |
| 19 | 34.6524 | d19 | air | asphere |
| 20 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 2.85942E-04 | -5.17854E-06 | 2.24117E-08 | 0 | 0 |
| 6 | 0 | 2.77898E-04 | 4.49772E-06 | 1.43029E-06 | -6.60172E-08 | 1.27352E-09 |
| 12 | 0 | -1.94634E-04 | 1.7017E-05 | 5.80854E-06 | -3.06144E-10 | 0 |
| 13 | 0 | 1.02931E-03 | 4.7817E-05 | 2.67269E-06 | 5.65734E-07 | 0 |
| 18 | 0 | -4.58527E-04 | 4.00892E-05 | -2.59597E-06 | 6.99106E-08 | -1.44628E-09 |
| 19 | 0 | -4.48892E-04 | 3.47638E-05 | -1.78782E-06 | 8.14501E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1747 | mm | 0.0207 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.58501 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.679 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 14.2138 | mm | 0.0569 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.56483 | mm | 0.00711 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.4588 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 38.9984 | mm | 0.156 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53711 | mm | 0.0195 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.5991 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
