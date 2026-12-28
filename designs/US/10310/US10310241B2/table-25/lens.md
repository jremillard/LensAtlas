# Zoom lens, 16 elements, 54.95 to 291.09 mm, f/4 to 5.85

- lens: US10310241B2/table-25
- source: US10310241B2
- example: Table 25, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 54.95 to 291.09
- f_number: 4 to 5.85
- half_field_deg: 15.1 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 16 elements
with spherical surfaces only. The focal length is 54.95 to 291.09 mm at f/4 to 5.85, with a half
field of 15.1 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d13 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 54.95 | 4 | 15.1 | 2 | 2.452 | 51.451 | 5.02 | 52.81788 |
| 2 | 139.85 | 4.86 | 5.7 | 26.455 | 15.849 | 22.194 | 6.361 | 67.337312 |
| 3 | 291.09 | 5.85 | 2.8 | 51.24 | 15.519 | 3 | 4.102 | 89.127519 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.128 | 6.401 | 1.51633 / 64.14 | element 1 |
| 2 | 525.186 | 0.15 | air |  |
| 3 | 100.847 | 1.7 | 1.79952 / 42.22 | element 2 |
| 4 | 43.884 | 7.527 | 1.48749 / 70.24 | element 3 |
| 5 | 321.688 | d5 | air |  |
| 6 | 107.759 | 1.7 | 1.744 / 44.79 | element 4 |
| 7 | 51.867 | 4.85 | 1.48749 / 70.24 | element 5 |
| 8 | -615.486 | d8 | air |  |
| 9 | -175.204 | 1.2 | 1.7725 / 49.6 | element 6 |
| 10 | 22.413 | 3.29 | 1.84666 / 23.78 | element 7 |
| 11 | 64.808 | 2 | air |  |
| 12 | -52.204 | 1.1 | 1.7725 / 49.6 | element 8 |
| 13 | 552.401 | d13 | air |  |
| 14 | 62.895 | 3.22 | 1.7725 / 49.6 | element 9 |
| 15 | -218.483 | 5 | air |  |
| 16 | 36.531 | 4.92 | 1.497 / 81.55 | element 10 |
| 17 | -57.196 | 1.2 | 1.85026 / 32.27 | element 11 |
| 18 | 82.066 | 2.7 | air |  |
| 19 | infinity | 14.387 | air | stop |
| 20 | 84.372 | 1.1 | 1.834 / 37.34 | element 12 |
| 21 | 37.252 | 1.02 | air |  |
| 22 | 195.08 | 4.54 | 1.59522 / 67.73 | element 13 |
| 23 | -49.305 | 0.2 | air |  |
| 24 | 28.817 | 3.73 | 1.618 / 63.33 | element 14 |
| 25 | 294.452 | d25 | air |  |
| 26 | -132.364 | 2.11 | 1.78472 / 25.68 | element 15 |
| 27 | -43.004 | 1.97 | air |  |
| 28 | -40.156 | 1 | 1.6968 / 55.53 | element 16 |
| 29 | 39.612 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 54.95 | mm | 0.22 | printed | TABLE-US-00025 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 52.82 | mm | 0.211 | printed | TABLE-US-00025 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.1 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 139.85 | mm | 0.559 | printed | TABLE-US-00025 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 67.339 | mm | 0.269 | printed | TABLE-US-00025 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.7 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 291.09 | mm | 1.16 | printed | TABLE-US-00025 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 89.121 | mm | 0.356 | printed | TABLE-US-00025 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.8 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
