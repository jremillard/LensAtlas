# Zoom lens, 14 elements, 56.475 to 291.112 mm, f/4.6 to 6.3

- lens: US10310241B2/table-5
- source: US10310241B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.475 to 291.112
- f_number: 4.6 to 6.3
- half_field_deg: 14.6 to 2.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 14 elements
with spherical surfaces only. The focal length is 56.475 to 291.112 mm at f/4.6 to 6.3, with a half
field of 14.6 to 2.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 56.475 | 4.6 | 14.6 | 2.392 | 53.667 | 4.422 | 52.790088 |
| 2 | 131.498 | 5.21 | 6.1 | 53.073 | 23.179 | 6.342 | 60.196942 |
| 3 | 291.112 | 6.3 | 2.7 | 85.419 | 3 | 3.681 | 80.528567 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.393 | 6.401 | 1.51633 / 64.14 | element 1 |
| 2 | 902.173 | 0.15 | air |  |
| 3 | 95.93 | 1.7 | 1.7725 / 49.6 | element 2 |
| 4 | 36.721 | 8.6 | 1.497 / 81.55 | element 3 |
| 5 | 141.796 | d5 | air |  |
| 6 | -177.869 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 29.098 | 3.29 | 1.84666 / 23.78 | element 5 |
| 8 | 86.418 | 2 | air |  |
| 9 | -62.371 | 1.1 | 1.757 / 47.82 | element 6 |
| 10 | -2093.121 | d10 | air |  |
| 11 | 99.539 | 3.22 | 1.7725 / 49.6 | element 7 |
| 12 | -149.308 | 0.2 | air |  |
| 13 | 36.913 | 4.92 | 1.43875 / 94.94 | element 8 |
| 14 | -59.665 | 1.2 | 1.85026 / 32.27 | element 9 |
| 15 | 214.161 | 2.7 | air |  |
| 16 | infinity | 14.6 | air | stop |
| 17 | 53.687 | 1.1 | 1.8061 / 33.27 | element 10 |
| 18 | 31.115 | 1.02 | air |  |
| 19 | 75.699 | 4.54 | 1.48749 / 70.24 | element 11 |
| 20 | -52.963 | 0.2 | air |  |
| 21 | 25.649 | 3.73 | 1.51633 / 64.14 | element 12 |
| 22 | 367.504 | d22 | air |  |
| 23 | -151.738 | 2.11 | 1.78472 / 25.68 | element 13 |
| 24 | -43.324 | 1.97 | air |  |
| 25 | -41.608 | 1 | 1.6968 / 55.53 | element 14 |
| 26 | 27.738 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.475 | mm | 0.226 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 52.79 | mm | 0.211 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.6 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 131.498 | mm | 0.526 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.197 | mm | 0.241 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.1 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 291.112 | mm | 1.16 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 80.531 | mm | 0.322 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.7 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
