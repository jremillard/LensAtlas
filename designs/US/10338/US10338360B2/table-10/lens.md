# Zoom lens, 16 elements, 56.487 to 289.281 mm, f/4.12 to 5.75

- lens: US10338360B2/table-10
- source: US10338360B2
- example: Table 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.487 to 289.281
- f_number: 4.12 to 5.75
- half_field_deg: 14.5 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 16 elements
with spherical surfaces only. The focal length is 56.487 to 289.281 mm at f/4.12 to 5.75, with a
half field of 14.5 to 2.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d13 | d25 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 56.487 | 4.12 | 14.5 | 2.392 | 37.25 | 3.01 | 52.030444 |
| 2 | 100.026 | 4.3 | 8 | 38.962 | 20.522 | 6.957 | 51.135002 |
| 3 | 289.281 | 5.75 | 2.8 | 86.683 | 3 | 3.302 | 67.830885 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.731 | 5.94 | 1.51633 / 64.14 | element 1 |
| 2 | 835.644 | 0.2 | air |  |
| 3 | 93.441 | 5.9 | 1.497 / 81.55 | element 2 |
| 4 | 264.691 | 0.834 | air |  |
| 5 | 231.354 | 1.7 | 1.7859 / 44.2 | element 3 |
| 6 | 52.84 | 8.27 | 1.48749 / 70.24 | element 4 |
| 7 | 557.551 | d7 | air |  |
| 8 | 511.658 | 1.2 | 1.7725 / 49.6 | element 5 |
| 9 | 19.983 | 2.96 | 1.84666 / 23.78 | element 6 |
| 10 | 50.884 | 3 | air |  |
| 11 | -51.918 | 2.9 | 1.80518 / 25.43 | element 7 |
| 12 | -24.951 | 1.1 | 1.9165 / 31.6 | element 8 |
| 13 | -1369.725 | d13 | air |  |
| 14 | 89.562 | 3.22 | 1.72916 / 54.68 | element 9 |
| 15 | -92.318 | 0.2 | air |  |
| 16 | 31.986 | 4.92 | 1.497 / 81.55 | element 10 |
| 17 | -55.705 | 1.2 | 1.8061 / 33.27 | element 11 |
| 18 | 110.26 | 2.7 | air |  |
| 19 | infinity | 15 | air | stop |
| 20 | 77.37 | 1.1 | 1.85026 / 32.27 | element 12 |
| 21 | 30.463 | 1.242 | air |  |
| 22 | 64.484 | 4.54 | 1.58913 / 61.13 | element 13 |
| 23 | -75.203 | 0.2 | air |  |
| 24 | 26.635 | 3.73 | 1.58313 / 59.37 | element 14 |
| 25 | 2317.443 | d25 | air |  |
| 26 | -169.009 | 2.11 | 1.78472 / 25.68 | element 15 |
| 27 | -39.96 | 2.028 | air |  |
| 28 | -34.456 | 1 | 1.6968 / 55.53 | element 16 |
| 29 | 31.788 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.487 | mm | 0.226 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 52.027 | mm | 0.208 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.5 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 100.026 | mm | 0.4 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.131 | mm | 0.205 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.0 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 289.281 | mm | 1.16 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.82 | mm | 0.271 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.8 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
