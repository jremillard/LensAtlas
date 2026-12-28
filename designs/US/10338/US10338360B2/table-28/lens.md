# Zoom lens, 16 elements, 56.037 to 290.976 mm, f/4.1 to 6.45

- lens: US10338360B2/table-28
- source: US10338360B2
- example: Table 28, TABLE-US-00028 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.037 to 290.976
- f_number: 4.1 to 6.45
- half_field_deg: 14.7 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 16 elements
with spherical surfaces only. The focal length is 56.037 to 290.976 mm at f/4.1 to 6.45, with a half
field of 14.7 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 56.037 | 4.1 | 14.7 | 2.338 | 23.63 | 3.824 | 20.83 | 14.449 | 38.067143 |
| 2 | 99.98 | 4.88 | 8.1 | 38.01 | 20.402 | 7.053 | 12.916 | 11.1 | 49.331892 |
| 3 | 290.976 | 6.45 | 2.8 | 76.959 | 7.614 | 19.841 | 2.172 | 3.408 | 67.777464 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.404 | 5.94 | 1.48749 / 70.24 | element 1 |
| 2 | 297.397 | 0.15 | air |  |
| 3 | 86.414 | 1.7 | 1.79952 / 42.22 | element 2 |
| 4 | 37.911 | 8.27 | 1.48749 / 70.24 | element 3 |
| 5 | 299.133 | d5 | air |  |
| 6 | -72.87 | 1.2 | 1.79952 / 42.22 | element 4 |
| 7 | 25.156 | 3.142 | 1.7552 / 27.51 | element 5 |
| 8 | 180.148 | 2.208 | air |  |
| 9 | -81.394 | 4.241 | 1.84666 / 23.88 | element 6 |
| 10 | -26.838 | 1.1 | 1.883 / 40.8 | element 7 |
| 11 | 223.027 | d11 | air |  |
| 12 | 111.937 | 3.859 | 1.603 / 65.44 | element 8 |
| 13 | -167.214 | 0.2 | air |  |
| 14 | 65.846 | 4.964 | 1.53775 / 74.7 | element 9 |
| 15 | -31.545 | 1.2 | 1.90366 / 31.31 | element 10 |
| 16 | -43.474 | 2.7 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -37.62 | 1.1 | 1.85026 / 32.27 | element 11 |
| 19 | -89.821 | d19 | air |  |
| 20 | 108.347 | 3.54 | 1.72 / 43.69 | element 12 |
| 21 | -50.926 | 0.2 | air |  |
| 22 | 43.634 | 5.272 | 1.497 / 81.55 | element 13 |
| 23 | -39.401 | 1 | 1.90366 / 31.31 | element 14 |
| 24 | -222.674 | d24 | air |  |
| 25 | -71.992 | 2.11 | 1.84666 / 23.78 | element 15 |
| 26 | -32.089 | 1 | 1.72916 / 54.68 | element 16 |
| 27 | 35.857 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.037 | mm | 0.224 | printed | TABLE-US-00028 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.059 | mm | 0.152 | printed | TABLE-US-00028 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.7 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00028 or the text next to it |
| f_2 | focal length | position 2 | 99.98 | mm | 0.4 | printed | TABLE-US-00028 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.322 | mm | 0.197 | printed | TABLE-US-00028 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.1 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00028 or the text next to it |
| f_3 | focal length | position 3 | 290.976 | mm | 1.16 | printed | TABLE-US-00028 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.757 | mm | 0.271 | printed | TABLE-US-00028 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.8 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
