# Zoom lens, 19 elements, 115.1 to 172.35 mm, f/3.89 to 5.82

- lens: US10254519B2/example-7
- source: US10254519B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 115.1 to 172.35
- f_number: 3.89 to 5.82
- half_field_deg: 10.76 to 7.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable-power optical system, optical device, and
method for manufacturing variable-power optical system". It has 19 elements with spherical surfaces
only. The focal length is 115.1 to 172.35 mm at f/3.89 to 5.82, with a half field of 10.76 to 7.05
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d25 | d29 | d32 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 115.1 | 3.89 | 10.76 | 36.928 | 2.861 | 22.554 | 38.792693 |
| 2 | 172.35 | 5.82 | 7.05 | 2 | 12.52 | 3.086 | 83.523249 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 65.7156 | 2.408 | air |  |
| 3 | 133.1096 | 6.347 | 1.603 / 65.44 | element 2 |
| 4 | -123.5925 | 0.2 | air |  |
| 5 | 132.9251 | 4.23 | 1.618 / 63.34 | element 3 |
| 6 | -4863.7382 | 0.2 | air |  |
| 7 | 49.2419 | 8.193 | 1.59319 / 67.9 | element 4 |
| 8 | -1419.3583 | 1.358 | air |  |
| 9 | -360.7282 | 1 | 1.804 / 46.6 | element 5 |
| 10 | 67.2891 | 0.984 | air |  |
| 11 | 98.3174 | 5.536 | 1.84666 / 23.78 | element 6 |
| 12 | -80.3928 | 1 | 1.67003 / 47.14 | element 7 |
| 13 | 57.3075 | 30.568 | air |  |
| 14 | -1099.7948 | 2.91 | 1.7432 / 49.26 | element 8 |
| 15 | -117.83 | 0.491 | air |  |
| 16 | -335.2753 | 1 | 1.7495 / 35.25 | element 9 |
| 17 | 29.7653 | 8.235 | 1.734 / 51.51 | element 10 |
| 18 | -59.6194 | 1 | air |  |
| 19 | -410.0361 | 1 | 1.804 / 46.6 | element 11 |
| 20 | 25.6785 | 4.226 | 1.80518 / 25.45 | element 12 |
| 21 | 67.4218 | 3.042 | air |  |
| 22 | infinity | 3.998 | air | stop |
| 23 | -34.6979 | 1 | 1.54072 / 46.97 | element 13 |
| 24 | -106.2485 | 2.595 | 1.834 / 37.18 | element 14 |
| 25 | -62.3688 | d25 | air |  |
| 26 | 102.3629 | 5.273 | 1.603 / 65.44 | element 15 |
| 27 | -190.8223 | 0.765 | air |  |
| 28 | 97.0702 | 4.965 | 1.5168 / 63.88 | element 16 |
| 29 | -516.8391 | d29 | air |  |
| 30 | 90.012 | 6.672 | 1.603 / 65.44 | element 17 |
| 31 | -89.3631 | 1 | 1.84666 / 23.78 | element 18 |
| 32 | 476.1681 | d32 | air |  |
| 33 | 960.7503 | 1 | 1.744 / 44.81 | element 19 |
| 34 | 45.9732 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 115.1 | mm | 0.46 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.8 | mm | 0.155 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 10.76 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 172.35 | mm | 0.689 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 83.53 | mm | 0.334 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
