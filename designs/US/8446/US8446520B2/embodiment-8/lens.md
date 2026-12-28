# Zoom lens, 10 elements, 5.264 to 12.367 mm, f/2.08 to 2.78

- lens: US8446520B2/embodiment-8
- source: US8446520B2
- example: Embodiment 8, TABLE-US-00023 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.264 to 12.367
- f_number: 2.08 to 2.78
- half_field_deg: 45.62 to 20.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 10 elements and 4 aspheric surfaces. The focal length is 5.264 to 12.367 mm at f/2.08 to
2.78, with a half field of 45.62 to 20.94 degrees. The table gives 3 positions.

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
| 1 | 5.264 | 2.07513 | 45.6219 | 23.4665 | 4.4715 | 4.2446 | 4.5276 | 0.880652 |
| 2 | 8.0389 | 2.35485 | 31.3656 | 9.9195 | 4.1353 | 4.932 | 6.2121 | 0.880378 |
| 3 | 12.3667 | 2.77604 | 20.9437 | 1.5 | 3 | 6.0621 | 8.8993 | 0.874265 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.882 | 1.85 | 1.8047 / 41 | element 1 |
| 2 | 7.916 | 4.841 | air | asphere |
| 3 | 12.749 | 2 | 1.94595 / 18 | element 2 |
| 4 | 16.635 | d4 | air |  |
| 5 | 11.926 | 1.632 | 1.80359 / 40.8 | element 3, asphere |
| 6 | 81.443 | 0.005 | 1.56732 / 42.8 | element 4 |
| 7 | 81.443 | 0.5 | 1.8061 / 33.3 | element 5 |
| 8 | 14.072 | d8 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 10.574 | 3 | 1.68863 / 52.8 | element 6, asphere |
| 11 | -38.116 | 0.3 | air |  |
| 12 | 11.727 | 1.625 | 1.83481 / 42.7 | element 7 |
| 13 | -17.692 | 0.005 | 1.56732 / 42.8 | element 8 |
| 14 | -17.692 | 0.894 | 1.7552 / 27.5 | element 9 |
| 15 | 5.847 | d15 | air |  |
| 16 | 20.085 | 1.287 | 1.60602 / 57.4 | element 10 |
| 17 | -46.855 | d17 | air | asphere |
| 18 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.96432 | 3.86726E-04 | -1.20023E-06 | 1.44052E-08 | -2.31846E-11 | 2.49554E-19 |
| 5 | 3.2767 | -2.62488E-04 | -8.11789E-06 | 1.84716E-07 | -1.1485E-08 | -7.28049E-20 |
| 10 | -0.152083 | -1.97624E-04 | 3.78296E-06 | -3.31425E-07 | 9.40208E-09 | 0 |
| 17 | 0 | 3.29937E-05 | 2.467E-06 | -7.44412E-07 | 5.43571E-08 | -1.4695E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.264 | mm | 0.0211 | printed | TABLE-US-00023 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88065 | mm | 0.006 | printed | TABLE-US-00023 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.6219 deg, position 1 | 4.625 | mm | 0.0925 | printed | TABLE-US-00023 or the text next to it |
| f_2 | focal length | position 2 | 8.0389 | mm | 0.0322 | printed | TABLE-US-00023 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.88038 | mm | 0.006 | printed | TABLE-US-00023 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 31.3656 deg, position 2 | 4.625 | mm | 0.0925 | printed | TABLE-US-00023 or the text next to it |
| f_3 | focal length | position 3 | 12.3667 | mm | 0.0495 | printed | TABLE-US-00023 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87429 | mm | 0.00618 | printed | TABLE-US-00023 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 20.9437 deg, position 3 | 4.625 | mm | 0.0925 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
