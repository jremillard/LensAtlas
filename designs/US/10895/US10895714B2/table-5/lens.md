# Zoom lens, 20 elements, 67.16 to 181.31 mm, f/4.1

- lens: US10895714B2/table-5
- source: US10895714B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 67.16 to 181.31
- f_number: 4.1
- half_field_deg: 17.86 to 6.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Optical system and optical apparatus
including the same". It has 20 elements with spherical surfaces only. The focal length is 67.16 to
181.31 mm at f/4.1, with a half field of 17.86 to 6.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d17 |
|---|---|---|---|---|---|---|
| 1 | 67.16 | 4.1 | 17.86 | 1.87 | 27.16 | 13.45 |
| 2 | 110.69 | 4.1 | 11.06 | 22.82 | 17.37 | 2.3 |
| 3 | 181.31 | 4.1 | 6.8 | 35.78 | 1 | 5.71 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.48 | 3.36 | 1.48749 / 70.23 | element 1 |
| 2 | 347.938 | 12.18 | air |  |
| 3 | 107.441 | 2.1 | 1.62606 / 39.09 | element 2 |
| 4 | 46.739 | 6.73 | 1.497 / 81.54 | element 3 |
| 5 | 302.58 | 0.15 | air |  |
| 6 | 71.156 | 5.26 | 1.43875 / 94.66 | element 4 |
| 7 | -729.623 | d7 | air |  |
| 8 | -393.869 | 1.1 | 1.91082 / 35.25 | element 5 |
| 9 | 38.677 | 4.89 | air |  |
| 10 | -46.952 | 1.15 | 1.48749 / 70.23 | element 6 |
| 11 | 45.354 | 4.31 | 1.84666 / 23.78 | element 7 |
| 12 | -102.877 | 0.64 | air |  |
| 13 | -62.785 | 1.15 | 1.7725 / 49.6 | element 8 |
| 14 | 1106.189 | d14 | air |  |
| 15 | 219.679 | 5.25 | 1.7725 / 49.6 | element 9 |
| 16 | -32.206 | 1.3 | 2.001 / 29.13 | element 10 |
| 17 | -67.327 | d17 | air |  |
| 18 | infinity | 0.15 | air | stop |
| 19 | 31.728 | 3.53 | 1.804 / 46.57 | element 11 |
| 20 | 72.353 | 2.95 | air |  |
| 21 | 36.352 | 5.58 | 1.90366 / 31.32 | element 12 |
| 22 | 17.617 | 4.98 | 1.497 / 81.54 | element 13 |
| 23 | 88.734 | 4.72 | air |  |
| 24 | 62.192 | 3.71 | 1.85478 / 24.8 | element 14 |
| 25 | -66.129 | 1 | 1.59551 / 39.24 | element 15 |
| 26 | 47.81 | 2.07 | air |  |
| 27 | -94.527 | 1 | 1.834 / 37.34 | element 16 |
| 28 | 39.028 | 2.4 | air |  |
| 29 | 204.293 | 2.82 | 1.91082 / 35.25 | element 17 |
| 30 | -78.35 | 0.15 | air |  |
| 31 | 58.344 | 6.17 | 1.48749 / 70.23 | element 18 |
| 32 | -25.5 | 1.4 | 1.91082 / 35.25 | element 19 |
| 33 | 103.33 | 9.39 | air |  |
| 34 | 92.382 | 4.64 | 1.6546 / 37.95 | element 20 |
| 35 | -70.742 | 50.39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 67.16 | mm | 0.269 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 50.39 | mm | 0.202 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 110.69 | mm | 0.443 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.39 | mm | 0.202 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 181.31 | mm | 0.725 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.39 | mm | 0.202 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
