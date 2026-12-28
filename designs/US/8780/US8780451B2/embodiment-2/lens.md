# Zoom lens, 8 elements, 14.49 to 40.53 mm, f/3.64 to 5.82

- lens: US8780451B2/embodiment-2
- source: US8780451B2
- example: Embodiment 2, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.53
- f_number: 3.64 to 5.82
- half_field_deg: 41.17 to 14.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 8 elements and 9 aspheric surfaces. The focal length is 14.49
to 40.53 mm at f/3.64 to 5.82, with a half field of 41.17 to 14.8 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4901 | 3.64081 | 41.1705 | 17.1452 | 3.1505 | 6.1365 | 14.198715 |
| 2 | 24.234 | 5.30486 | 24.3636 | 6.6315 | 8.9183 | 6.1547 | 14.198586 |
| 3 | 40.5302 | 5.82421 | 14.8033 | 0.6 | 17.7188 | 7.8054 | 14.198091 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.2641 | 0.9 | 1.81 / 41 | element 1, asphere |
| 2 | 10.3893 | 5.2825 | air | asphere |
| 3 | -26.1393 | 0.6 | 1.618 / 63.4 | element 2 |
| 4 | 55.8234 | 0.2 | air |  |
| 5 | 12.4589 | 1.3657 | 2.0196 / 21.5 | element 3, asphere |
| 6 | 17.9307 | d6 | air | asphere |
| 7 | 11.9124 | 3.0809 | 1.772 / 50 | element 4, asphere |
| 8 | -72.9773 | 1.5 | air | asphere |
| 9 | infinity | 1.5 | air | stop |
| 10 | 578.367 | 0.3 | 1.8061 / 33.3 | element 5 |
| 11 | 7.325 | 2.6438 | 1.497 / 81.6 | element 6 |
| 12 | -14.7664 | d12 | air |  |
| 13 | -93.8491 | 0.5 | 1.54 / 56 | element 7, asphere |
| 14 | 13.1294 | d14 | air | asphere |
| 15 | 40.6889 | 3.0648 | 1.854 / 40.4 | element 8, asphere |
| 16 | -64.4897 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.2066E-05 | -1.76669E-07 | 0 | 0 |
| 2 | 0 | 2.37301E-05 | 4.41999E-07 | 0 | 0 |
| 5 | 0 | -1.43956E-04 | 1.78509E-06 | 0 | 0 |
| 6 | 0 | -7.82448E-05 | 1.98131E-06 | 0 | 0 |
| 7 | 0 | -2.77853E-05 | 3.01868E-07 | 0 | 0 |
| 8 | 0 | 9.37123E-05 | -1.02967E-07 | 8.87091E-09 | -6.7456E-11 |
| 13 | 0 | -1.64682E-04 | 6.28293E-07 | 0 | 0 |
| 14 | 0 | -1.42056E-04 | -1.38794E-07 | 0 | 0 |
| 15 | 0 | 1.88815E-05 | -5.91514E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4901 | mm | 0.058 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.1705 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 24.234 | mm | 0.0969 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.3636 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 40.5302 | mm | 0.162 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.8033 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
