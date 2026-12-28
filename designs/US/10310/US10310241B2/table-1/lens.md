# Zoom lens, 14 elements, 56.5 to 291.188 mm, f/4.6 to 6.48

- lens: US10310241B2/table-1
- source: US10310241B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.5 to 291.188
- f_number: 4.6 to 6.48
- half_field_deg: 14.5 to 2.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 14 elements
with spherical surfaces only. The focal length is 56.5 to 291.188 mm at f/4.6 to 6.48, with a half
field of 14.5 to 2.7 degrees. The table gives 3 positions.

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
| 1 | 56.5 | 4.6 | 14.5 | 2.392 | 39.049 | 3.01 | 52.476313 |
| 2 | 132.085 | 5.14 | 6 | 53.371 | 18.199 | 5.736 | 57.973426 |
| 3 | 291.188 | 6.48 | 2.7 | 79.101 | 3.044 | 3.31 | 81.827997 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.223 | 5.94 | 1.51633 / 64.14 | element 1 |
| 2 | 990.033 | 0.15 | air |  |
| 3 | 119.74 | 1.7 | 1.7859 / 44.2 | element 2 |
| 4 | 41.913 | 8.27 | 1.48749 / 70.24 | element 3 |
| 5 | 533.575 | d5 | air |  |
| 6 | -200.863 | 1.2 | 1.79952 / 42.22 | element 4 |
| 7 | 20.538 | 2.96 | 1.84666 / 23.78 | element 5 |
| 8 | 77.368 | 2.101 | air |  |
| 9 | -49.938 | 1.1 | 1.804 / 46.58 | element 6 |
| 10 | 3743.504 | d10 | air |  |
| 11 | 74.271 | 3.22 | 1.72916 / 54.68 | element 7 |
| 12 | -101.46 | 0.2 | air |  |
| 13 | 33.328 | 4.92 | 1.497 / 81.55 | element 8 |
| 14 | -58.601 | 1.2 | 1.8061 / 33.27 | element 9 |
| 15 | 97.682 | 2.7 | air |  |
| 16 | infinity | 15.026 | air | stop |
| 17 | 78.451 | 1.1 | 1.8061 / 33.27 | element 10 |
| 18 | 30.401 | 1.242 | air |  |
| 19 | 67.476 | 4.54 | 1.58913 / 61.13 | element 11 |
| 20 | -67.476 | 0.2 | air |  |
| 21 | 26.356 | 3.73 | 1.58313 / 59.37 | element 12 |
| 22 | 200.093 | d22 | air |  |
| 23 | -225.082 | 2.11 | 1.78472 / 25.68 | element 13 |
| 24 | -47.838 | 1.968 | air |  |
| 25 | -44.791 | 1 | 1.6968 / 55.53 | element 14 |
| 26 | 29.861 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.5 | mm | 0.226 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 52.474 | mm | 0.21 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.5 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 132.085 | mm | 0.528 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.967 | mm | 0.232 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.0 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 291.188 | mm | 1.16 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 81.814 | mm | 0.327 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.7 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
