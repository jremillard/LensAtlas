# Zoom lens, 18 elements, 47.514 to 59.393 mm, f/3.4

- lens: US9116331B2/example-4
- source: US9116331B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 47.514 to 59.393
- f_number: 3.4
- half_field_deg: 21.46 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA ADVANCED LAYERS, INC. from the patent "Projection lens system having
variable magnification". It has 18 elements with spherical surfaces only. The focal length is 47.514
to 59.393 mm at f/3.4, with a half field of 21.46 to 17.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d12 | d18 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 47.514 | 3.401 | 21.459 | 97.952 | 4.376 | 3.04 | 22.573 | 3.837 |
| 2 | 52.793 | 3.401 | 19.446 | 84.823 | 25.939 | 3.089 | 13.773 | 4.155 |
| 3 | 59.393 | 3.4 | 17.401 | 72.952 | 47.811 | 3 | 3 | 5.016 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 253.74 | 13.058 | 1.5168 / 64.2 | element 1 |
| 2 | -909.688 | 0.3 | air |  |
| 3 | 782.738 | 7 | 1.497 / 81.61 | element 2 |
| 4 | 92.067 | 15.706 | air |  |
| 5 | 834.102 | 4 | 1.497 / 81.61 | element 3 |
| 6 | 125.184 | 29.774 | air |  |
| 7 | -69.594 | 5 | 1.60342 / 38 | element 4 |
| 8 | 1088.314 | 4.617 | air |  |
| 9 | -1133.268 | 23.718 | 1.7725 / 49.65 | element 5 |
| 10 | -87.531 | 60.198 | air |  |
| 11 | 68.027 | 6.422 | 1.6727 / 32.17 | element 6 |
| 12 | 79.601 | d12 | air |  |
| 13 | -105.942 | 3 | 1.56883 / 56.04 | element 7 |
| 14 | 63.75 | 2.131 | air |  |
| 15 | 67.186 | 15.612 | 1.497 / 81.61 | element 8 |
| 16 | -109.671 | 0.3 | air |  |
| 17 | 173.604 | 7.318 | 1.497 / 81.61 | element 9 |
| 18 | -298.846 | d18 | air |  |
| 19 | -82.905 | 2 | 1.497 / 81.61 | element 10 |
| 20 | 155.543 | d20 | air |  |
| 21 | 107.858 | 3.47 | 1.6727 / 32.17 | element 11 |
| 22 | 155.7 | d22 | air |  |
| 23 | 71.507 | 4.013 | 1.6727 / 32.17 | element 12 |
| 24 | 141.972 | d24 | air |  |
| 25 | infinity | 60.617 | air | stop |
| 26 | -48.837 | 2.193 | 1.8061 / 40.73 | element 13 |
| 27 | 411.927 | 2.614 | air |  |
| 28 | 2356.531 | 10.595 | 1.497 / 81.61 | element 14 |
| 29 | -55.499 | 0.3 | air |  |
| 30 | 185.845 | 11.34 | 1.497 / 81.61 | element 15 |
| 31 | -92.2 | 0.3 | air |  |
| 32 | 132.984 | 3 | 1.7433 / 49.23 | element 16 |
| 33 | 88.416 | 4.124 | air |  |
| 34 | 136.765 | 8.615 | 1.497 / 81.61 | element 17 |
| 35 | -306.015 | 0.3 | air |  |
| 36 | 109.334 | 7.049 | 1.497 / 81.61 | element 18 |
| 37 | 600.954 | 24.536 | air |  |
| 38 | infinity | 116.5 | 1.5168 / 64.2 |  |
| 39 | infinity | 5 | air |  |
| 40 | infinity | 3 | 1.48749 / 70.45 |  |
| 41 | infinity | 0.5 | air |  |
| 42 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 47.514 | mm | 0.19 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 108.884 | mm | 0.436 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 21.459 deg, position 1 | 18.68 | mm | 0.374 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 52.793 | mm | 0.211 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 108.875 | mm | 0.435 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.446 deg, position 2 | 18.68 | mm | 0.374 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 59.393 | mm | 0.238 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 108.871 | mm | 0.435 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.401 deg, position 3 | 18.68 | mm | 0.374 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, distance
  to the image.
