# Zoom lens, 17 elements, 70.21 to 198.32 mm, f/2.9

- lens: US8913328B2/table-13
- source: US8913328B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70.21 to 198.32
- f_number: 2.9
- half_field_deg: 17.8 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Four group zoom lens system". It
has 17 elements with spherical surfaces only. The focal length is 70.21 to 198.32 mm at f/2.9, with
a half field of 17.8 to 6.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 | d15 | d21 | d36 |
|---|---|---|---|---|---|---|---|---|
| 1 | 70.21 | 2.9 | 17.8 | 22.46 | 3.43 | 32.85 | 53.02 | 2.48817 |
| 2 | 118.15 | 3 | 10.4 | 17.2 | 58.65 | 21.4 | 14.51 | 2.488066 |
| 3 | 198.32 | 2.9 | 6.1 | 23.42 | 84.1 | 1.28 | 2.96 | 2.479947 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1078.793 | 3.64 | 1.6727 / 32.2 | element 1 |
| 2 | 228.294 | 1.82 | air |  |
| 3 | 318.254 | 15.02 | 1.497 / 81.6 | element 2 |
| 4 | -283.104 | 0.45 | air |  |
| 5 | 160.24 | 9.97 | 1.48749 / 70.4 | element 3 |
| 6 | 402.704 | d6 | air |  |
| 7 | 121.556 | 14.61 | 1.497 / 81.6 | element 4 |
| 8 | 1644.39 | d8 | air |  |
| 9 | -332.485 | 3.18 | 1.8042 / 46.5 | element 5 |
| 10 | 92.022 | 3.79 | air |  |
| 11 | -115.625 | 3.18 | 1.618 / 63.4 | element 6 |
| 12 | 49.051 | 7.68 | 1.84666 / 23.8 | element 7 |
| 13 | -769.319 | 1.7 | air |  |
| 14 | -162.801 | 3.18 | 1.834 / 37.3 | element 8 |
| 15 | 134.984 | d15 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | -900.404 | 5.32 | 1.72916 / 54.7 | element 9 |
| 18 | -101.728 | 0.23 | air |  |
| 19 | 93.925 | 8.62 | 1.497 / 81.6 | element 10 |
| 20 | -80.655 | 2.28 | 1.84666 / 23.8 | element 11 |
| 21 | -185.427 | d21 | air |  |
| 22 | 58.914 | 4.7 | 1.72916 / 54.7 | element 12 |
| 23 | 117.106 | 0.23 | air |  |
| 24 | 29.271 | 11.83 | 1.497 / 81.6 | element 13 |
| 25 | 105.898 | 4.09 | 1.58267 / 46.6 | element 14 |
| 26 | 22.521 | 17.32 | air |  |
| 27 | 102.961 | 6.63 | 1.6968 / 55.5 | element 15 |
| 28 | -77.29 | 3.1 | air |  |
| 29 | -41.651 | 2.05 | 1.744 / 44.9 | element 16 |
| 30 | 87.545 | 0.23 | air |  |
| 31 | 49.088 | 9.35 | 1.48749 / 70.4 | element 17 |
| 32 | -93.64 | 22.75 | air |  |
| 33 | infinity | 2.5 | 1.51633 / 64.1 |  |
| 34 | infinity | 9.19 | air |  |
| 35 | infinity | 2.27 | 1.51633 / 64.1 |  |
| 36 | infinity | d36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70.21 | mm | 0.281 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.49 | mm | 0.0351 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 17.8 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 118.15 | mm | 0.473 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.49 | mm | 0.0591 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.4 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 198.32 | mm | 0.793 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.48 | mm | 0.0992 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.1 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
