# Zoom lens, 15 elements, 15.3 to 45 mm, f/2.9

- lens: US9696530B2/table-19
- source: US9696530B2
- example: Table 19, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.3 to 45
- f_number: 2.9
- half_field_deg: 18.6 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 15 elements
with spherical surfaces only. The focal length is 15.3 to 45 mm at f/2.9, with a half field of 18.6
to 6.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d18 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 15.3 | 2.9 | 18.6 | 1.4 | 14.255 | 3.919 | 1.301081 |
| 2 | 28 | 2.8 | 9.9 | 8.589 | 8.404 | 2.581 | 1.301391 |
| 3 | 45 | 2.9 | 6.1 | 11.46 | 1.091 | 7.022 | 1.302546 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.303 | 1 | 1.79563 / 39.9 | element 1 |
| 2 | 19.268 | 3.781 | 1.497 / 81.6 | element 2 |
| 3 | 48.083 | 0.2 | air |  |
| 4 | 24.523 | 4.215 | 1.48749 / 70.2 | element 3 |
| 5 | -250 | 4 | air |  |
| 6 | 27.212 | 2.592 | 1.497 / 81.6 | element 4 |
| 7 | 402.644 | d7 | air |  |
| 8 | -47.02 | 0.8 | 1.804 / 46.9 | element 5 |
| 9 | 11.717 | 1.712 | air |  |
| 10 | -21.364 | 0.8 | 1.48749 / 70.2 | element 6 |
| 11 | 12.332 | 1.561 | 1.84666 / 23.8 | element 7 |
| 12 | 64.936 | 0.582 | air |  |
| 13 | -82.104 | 0.75 | 1.72916 / 54.7 | element 8 |
| 14 | -102.924 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 35 | 2.511 | 1.65011 / 50.2 | element 9 |
| 17 | -10.04 | 0.75 | 1.80518 / 25.4 | element 10 |
| 18 | -24.445 | d18 | air |  |
| 19 | 29.49 | 1.216 | 1.7725 / 49.6 | element 11 |
| 20 | 86.811 | 0.25 | air |  |
| 21 | 7.898 | 2.85 | 1.497 / 81.6 | element 12 |
| 22 | 2095.896 | 0.75 | 1.65844 / 50.9 | element 13 |
| 23 | 9.445 | 5.751 | air |  |
| 24 | 26.95 | 1.85 | 1.60562 / 43.7 | element 14 |
| 25 | -11.864 | 1.091 | air |  |
| 26 | -7.547 | 0.8 | 1.801 / 35 | element 15 |
| 27 | -26.628 | 8.2 | air |  |
| 28 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.3 | mm | 0.0612 | printed | TABLE-US-00019 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.3 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 18.6 deg, position 1 | 5 | mm | 0.1 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | TABLE-US-00019 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.3 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.9 deg, position 2 | 5 | mm | 0.1 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 45 | mm | 0.18 | printed | TABLE-US-00019 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.3 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.1 deg, position 3 | 5 | mm | 0.1 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
