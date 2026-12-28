# Zoom lens, 15 elements, 71.999 to 291.198 mm, f/4.1 to 6.4

- lens: US10338360B2/table-25
- source: US10338360B2
- example: Table 25, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.999 to 291.198
- f_number: 4.1 to 6.4
- half_field_deg: 11.2 to 2.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 15 elements
with spherical surfaces only. The focal length is 71.999 to 291.198 mm at f/4.1 to 6.4, with a half
field of 11.2 to 2.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 71.999 | 4.1 | 11.2 | 3.908 | 25.643 | 4.503 | 20.239 | 22.018 | 39.002557 |
| 2 | 147.929 | 4.96 | 5.4 | 49.052 | 16.628 | 19.698 | 14.059 | 16.569 | 44.451794 |
| 3 | 291.198 | 6.4 | 2.7 | 73.418 | 8.09 | 40.916 | 1.379 | 3.3 | 57.719377 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.212 | 5.94 | 1.48749 / 70.24 | element 1 |
| 2 | 579.395 | 0.15 | air |  |
| 3 | 98.922 | 1.7 | 1.762 / 40.1 | element 2 |
| 4 | 45.041 | 8.27 | 1.497 / 81.55 | element 3 |
| 5 | 253.781 | d5 | air |  |
| 6 | -186.376 | 1.2 | 1.8044 / 39.58 | element 4 |
| 7 | 23.884 | 2.96 | 1.84666 / 23.78 | element 5 |
| 8 | 167.039 | 2.101 | air |  |
| 9 | -52.427 | 1.1 | 1.804 / 46.58 | element 6 |
| 10 | 278.728 | d10 | air |  |
| 11 | -120.109 | 3.22 | 1.65844 / 50.88 | element 7 |
| 12 | -37.628 | 0.2 | air |  |
| 13 | 46.936 | 4.92 | 1.497 / 81.55 | element 8 |
| 14 | -58.295 | 1.2 | 1.90366 / 31.31 | element 9 |
| 15 | -165.766 | 2.7 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -37.889 | 1.1 | 1.8044 / 39.58 | element 10 |
| 18 | -81.68 | d18 | air |  |
| 19 | -257.534 | 3.54 | 1.7725 / 49.62 | element 11 |
| 20 | -41.773 | 0.2 | air |  |
| 21 | 55.108 | 5.272 | 1.48749 / 70.24 | element 12 |
| 22 | -38.704 | 1 | 1.90366 / 31.31 | element 13 |
| 23 | -111.116 | d23 | air |  |
| 24 | -467.599 | 2.11 | 1.84666 / 23.78 | element 14 |
| 25 | -45.763 | 1 | 1.7725 / 49.6 | element 15 |
| 26 | 33.276 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.999 | mm | 0.288 | printed | TABLE-US-00025 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.001 | mm | 0.156 | printed | TABLE-US-00025 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.2 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 147.929 | mm | 0.592 | printed | TABLE-US-00025 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.45 | mm | 0.178 | printed | TABLE-US-00025 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.4 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 291.198 | mm | 1.16 | printed | TABLE-US-00025 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.719 | mm | 0.231 | printed | TABLE-US-00025 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.7 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
