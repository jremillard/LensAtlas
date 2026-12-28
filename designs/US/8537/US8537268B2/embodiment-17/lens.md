# Zoom lens, 10 elements, 5.27 to 12.372 mm, f/2.07 to 2.8

- lens: US8537268B2/embodiment-17
- source: US8537268B2
- example: Embodiment 17, TABLE-US-00048 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.27 to 12.372
- f_number: 2.07 to 2.8
- half_field_deg: 45.6 to 21.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 10 elements and 4 aspheric surfaces. The focal length is 5.27 to 12.372 mm at f/2.07 to 2.8,
with a half field of 45.6 to 21.06 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.2702 | 2.07005 | 45.6031 | 22.2482 | 4.4534 | 4.2945 | 4.5107 | 0.882233 |
| 2 | 8.0448 | 2.36326 | 31.469 | 9.506 | 4.0835 | 5.2505 | 6.1332 | 0.878379 |
| 3 | 12.3723 | 2.7978 | 21.0569 | 1.5 | 3 | 6.7554 | 8.8215 | 0.868602 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.59 | 2.3 | 1.8047 / 41 | element 1 |
| 2 | 7.759 | 4.68 | air | asphere |
| 3 | 12.815 | 2 | 1.94595 / 18 | element 2 |
| 4 | 17.026 | d4 | air |  |
| 5 | 11.648 | 1.633 | 1.80359 / 40.8 | element 3, asphere |
| 6 | 73.63 | 0.005 | 1.56732 / 42.8 | element 4 |
| 7 | 73.63 | 0.5 | 1.8061 / 33.3 | element 5 |
| 8 | 13.646 | d8 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 10.831 | 3 | 1.68863 / 52.8 | element 6, asphere |
| 11 | -35.957 | 0.542 | air |  |
| 12 | 11.803 | 1.647 | 1.83481 / 42.7 | element 7 |
| 13 | -16.168 | 0.005 | 1.56732 / 42.8 | element 8 |
| 14 | -16.168 | 0.748 | 1.7552 / 27.5 | element 9 |
| 15 | 5.963 | d15 | air |  |
| 16 | 16.814 | 1.333 | 1.60602 / 57.4 | element 10 |
| 17 | -72.794 | d17 | air | asphere |
| 18 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.78338 | 3.52348E-04 | -7.13864E-07 | 9.88809E-09 | -1.11865E-11 | 2.49552E-19 |
| 5 | 3.14316 | -2.72012E-04 | -8.681E-06 | 2.11725E-07 | -1.27938E-08 | -7.28067E-20 |
| 10 | -0.183073 | -1.93865E-04 | 3.83726E-06 | -3.04057E-07 | 7.83423E-09 | 0 |
| 17 | 0 | 2.42821E-05 | 4.32043E-06 | -8.91145E-07 | 5.93876E-08 | -1.4695E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2702 | mm | 0.0211 | printed | TABLE-US-00048 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88223 | mm | 0.006 | printed | TABLE-US-00048 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.6031 deg, position 1 | 4.625 | mm | 0.0925 | printed | TABLE-US-00048 or the text next to it |
| f_2 | focal length | position 2 | 8.0448 | mm | 0.0322 | printed | TABLE-US-00048 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87839 | mm | 0.006 | printed | TABLE-US-00048 or the text next to it |
| f_3 | focal length | position 3 | 12.3723 | mm | 0.0495 | printed | TABLE-US-00048 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.86863 | mm | 0.00619 | printed | TABLE-US-00048 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
