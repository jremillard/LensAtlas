# Zoom lens, 11 elements, 3.62 to 35 mm, f/3.2 to 4.5

- lens: US8264780B2/table-21
- source: US8264780B2
- example: Table 21, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.62 to 35
- f_number: 3.2 to 4.5
- half_field_deg: 43.4 to 4.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 11
elements and 6 aspheric surfaces. The focal length is 3.62 to 35 mm at f/3.2 to 4.5, with a half
field of 43.4 to 4.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.62 | 3.2 | 43.4 | 0.34 | 8.446 | 3.764 | 1.961 | 0.590272 |
| 2 | 13 | 4.6 | 12.4 | 8.655 | 3.414 | 7.229 | 3.622 | 0.591311 |
| 3 | 35 | 4.5 | 4.6 | 15.168 | 1 | 8.346 | 1.714 | 0.58741 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.553 | 0.65 | 1.90366 / 31.3 | element 1 |
| 2 | 14.535 | 0.218 | air |  |
| 3 | 16.021 | 1.847 | 1.497 / 81.6 | element 2 |
| 4 | 112.7 | 0.07 | air |  |
| 5 | 15.654 | 2.012 | 1.59282 / 68.6 | element 3 |
| 6 | -329.969 | d6 | air |  |
| 7 | -94.994 | 0.58 | 1.883 / 40.8 | element 4 |
| 8 | 3.482 | 1.345 | air |  |
| 9 | 18.025 | 0.5 | 1.7725 / 49.6 | element 5 |
| 10 | 5.288 | 0.072 | air |  |
| 11 | 5.349 | 0.94 | 2.00178 / 19.3 | element 6, asphere |
| 12 | 14.448 | d12 | air | asphere |
| 13 | infinity | 0.5 | air | stop |
| 14 | 6.367 | 1 | 1.58989 / 66.8 | element 7, asphere |
| 15 | -29.985 | 0.072 | air | asphere |
| 16 | 4.266 | 1.52 | 1.48749 / 70.4 | element 8 |
| 17 | -3.567 | 0.5 | 1.834 / 37.3 | element 9 |
| 18 | -6.677 | 0.07 | air |  |
| 19 | 5.292 | 0.5 | 1.90366 / 31.3 | element 10 |
| 20 | 2.635 | d20 | air |  |
| 21 | 9.613 | 1.1 | 1.54358 / 55.7 | element 11, asphere |
| 22 | 46.13 | d22 | air | asphere |
| 23 | infinity | 0.35 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.51 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.986E-04 | -1.292E-04 | 2.085E-05 | -6.747E-06 |
| 12 | 0 | -1.518E-03 | 1.051E-04 | -6.093E-05 | 0 |
| 14 | -1 | -5.127E-04 | 1.721E-04 | -1.848E-05 | 0 |
| 15 | 0 | 2.027E-04 | 4.308E-05 | -1.203E-05 | 0 |
| 21 | 0 | -9.038E-04 | -1.318E-04 | 1.302E-06 | 0 |
| 22 | 0 | -1.126E-03 | -2.269E-04 | 6.45E-06 | -6.082E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.62 | mm | 0.0145 | printed | TABLE-US-00021 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.4 deg, position 1 | 2.9 | mm | 0.058 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 13 | mm | 0.052 | printed | TABLE-US-00021 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.0065 | printed | TABLE-US-00021 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.4 deg, position 2 | 2.9 | mm | 0.058 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 35 | mm | 0.14 | printed | TABLE-US-00021 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0175 | printed | TABLE-US-00021 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.6 deg, position 3 | 2.9 | mm | 0.058 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (no ray gets through): no ray gets through at this field.
