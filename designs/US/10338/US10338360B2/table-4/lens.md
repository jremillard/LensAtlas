# Zoom lens, 14 elements, 56.498 to 289.884 mm, f/4.5 to 6.27

- lens: US10338360B2/table-4
- source: US10338360B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.498 to 289.884
- f_number: 4.5 to 6.27
- half_field_deg: 14.5 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 14 elements
with spherical surfaces only. The focal length is 56.498 to 289.884 mm at f/4.5 to 6.27, with a half
field of 14.5 to 2.8 degrees. The table gives 3 positions.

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
| 1 | 56.498 | 4.5 | 14.5 | 13.914 | 34.066 | 3.01 | 51.990243 |
| 2 | 99.947 | 4.79 | 8 | 50.109 | 19.088 | 6.188 | 52.270307 |
| 3 | 289.884 | 6.27 | 2.8 | 93.695 | 3 | 4.549 | 76.267013 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.353 | 5.94 | 1.51633 / 64.14 | element 1 |
| 2 | 591.562 | 0.15 | air |  |
| 3 | 103.075 | 1.7 | 1.7859 / 44.2 | element 2 |
| 4 | 41.348 | 8.27 | 1.48749 / 70.24 | element 3 |
| 5 | 211.702 | d5 | air |  |
| 6 | -241.38 | 1.2 | 1.7859 / 44.2 | element 4 |
| 7 | 17.988 | 2.96 | 1.84666 / 23.78 | element 5 |
| 8 | 88.074 | 2.101 | air |  |
| 9 | -51.768 | 1.1 | 1.91082 / 35.25 | element 6 |
| 10 | 183.198 | d10 | air |  |
| 11 | 160.717 | 3.22 | 1.72916 / 54.68 | element 7 |
| 12 | -90.648 | 0.2 | air |  |
| 13 | 26.431 | 4.92 | 1.497 / 81.55 | element 8 |
| 14 | -41.142 | 1.2 | 1.8061 / 33.27 | element 9 |
| 15 | 313.76 | 2.7 | air |  |
| 16 | infinity | 8.933 | air | stop |
| 17 | 62.054 | 1.1 | 1.8061 / 33.27 | element 10 |
| 18 | 25.205 | 1.242 | air |  |
| 19 | 109.122 | 4.54 | 1.58913 / 61.13 | element 11 |
| 20 | -57.553 | 0.2 | air |  |
| 21 | 24.527 | 3.73 | 1.58313 / 59.37 | element 12 |
| 22 | -231.862 | d22 | air |  |
| 23 | -100.601 | 2.11 | 1.84666 / 23.78 | element 13 |
| 24 | -36.003 | 1.952 | air |  |
| 25 | -32.813 | 1 | 1.755 / 52.32 | element 14 |
| 26 | 33.533 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.498 | mm | 0.226 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 51.996 | mm | 0.208 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.5 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 99.947 | mm | 0.4 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.274 | mm | 0.209 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.0 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 289.884 | mm | 1.16 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 76.272 | mm | 0.305 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.8 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
