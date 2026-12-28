# Zoom lens, 17 elements, 55.22 to 293.26 mm, f/4.44 to 5.88

- lens: US8339713B2/example-3
- source: US8339713B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 55.22 to 293.26
- f_number: 4.44 to 5.88
- half_field_deg: 14.95 to 2.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing zoom optical system". It has 17 elements with spherical surfaces only. The focal
length is 55.22 to 293.26 mm at f/4.44 to 5.88, with a half field of 14.95 to 2.78 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d20 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 55.22 | 4.44 | 14.95 | 3.6 | 40.01 | 12.42 | 6.36 | 41.38237 |
| 2 | 131.79 | 4.85 | 6.11 | 42.02 | 23.72 | 12.75 | 5.42 | 48.43372 |
| 3 | 293.26 | 5.88 | 2.78 | 54.52 | 2.4 | 14.02 | 3.84 | 70.428492 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 258.8169 | 4.4 | 1.5168 / 64.11 | element 1 |
| 2 | -258.8169 | 0.2 | air |  |
| 3 | 73.2475 | 2 | 1.78472 / 25.68 | element 2 |
| 4 | 50.6603 | 8.2 | 1.497 / 81.54 | element 3 |
| 5 | 614.5655 | d5 | air |  |
| 6 | -307.1604 | 1.2 | 1.741 / 52.67 | element 4 |
| 7 | 19.8433 | 3.86 | 1.84666 / 23.78 | element 5 |
| 8 | 47.7637 | 3.4 | air |  |
| 9 | -53.5015 | 1.2 | 1.804 / 46.57 | element 6 |
| 10 | 184.3593 | d10 | air |  |
| 11 | infinity | 1.8 | air | stop |
| 12 | 55.7895 | 3.1 | 1.6968 / 55.52 | element 7 |
| 13 | -124.374 | 0.2 | air |  |
| 14 | 61.2057 | 3.1 | 1.6968 / 55.52 | element 8 |
| 15 | 206.589 | 0.2 | air |  |
| 16 | 42.8739 | 4.8 | 1.497 / 81.54 | element 9 |
| 17 | -58.0379 | 1.2 | 1.90366 / 31.27 | element 10 |
| 18 | 37.2068 | 0.78 | air |  |
| 19 | 26.9337 | 4.6 | 1.55208 / 64.52 | element 11 |
| 20 | -1082.9155 | d20 | air |  |
| 21 | 322.5905 | 1.06 | 1.741 / 52.67 | element 12 |
| 22 | 18.0704 | 1.94 | 1.9503 / 29.37 | element 13 |
| 23 | 29.0384 | d23 | air |  |
| 24 | 54.0053 | 4.5 | 1.68893 / 31.07 | element 14 |
| 25 | -27.0985 | 3 | 1.74047 / 45.12 | element 15 |
| 26 | -54.1321 | 2.74 | air |  |
| 27 | -28.5027 | 4 | 1.48749 / 70.4 | element 16 |
| 28 | -15.5068 | 2 | 1.801 / 34.96 | element 17 |
| 29 | -43.4369 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 55.22 | mm | 0.221 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.36 | mm | 0.165 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.95 deg, position 1 | 14.5 | mm | 0.29 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 131.79 | mm | 0.527 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.41 | mm | 0.194 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 293.26 | mm | 1.17 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.45 | mm | 0.282 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
