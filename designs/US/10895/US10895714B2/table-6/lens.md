# Zoom lens, 20 elements, 71.96 to 191.62 mm, f/4.1

- lens: US10895714B2/table-6
- source: US10895714B2
- example: Table 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.96 to 191.62
- f_number: 4.1
- half_field_deg: 16.73 to 6.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Optical system and optical apparatus
including the same". It has 20 elements with spherical surfaces only. The focal length is 71.96 to
191.62 mm at f/4.1, with a half field of 16.73 to 6.44 degrees. The table gives 3 positions.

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
| 1 | 71.96 | 4.1 | 16.73 | 2.05 | 27.92 | 13.04 |
| 2 | 117.4 | 4.1 | 10.44 | 22.87 | 18.17 | 1.97 |
| 3 | 191.62 | 4.1 | 6.44 | 35.96 | 1.85 | 5.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.282 | 3.27 | 1.48749 / 70.23 | element 1 |
| 2 | 263.809 | 12.17 | air |  |
| 3 | 92.817 | 2.1 | 1.72439 / 32.05 | element 2 |
| 4 | 53.958 | 6.08 | 1.497 / 81.54 | element 3 |
| 5 | 573.02 | 0.15 | air |  |
| 6 | 80.74 | 4.74 | 1.43875 / 94.66 | element 4 |
| 7 | -3060.828 | d7 | air |  |
| 8 | -401.987 | 1.1 | 1.91082 / 35.25 | element 5 |
| 9 | 38.614 | 4.35 | air |  |
| 10 | -51.918 | 1.15 | 1.48749 / 70.23 | element 6 |
| 11 | 43.108 | 4.33 | 1.84666 / 23.78 | element 7 |
| 12 | -113.084 | 0.79 | air |  |
| 13 | -59.69 | 1.15 | 1.7725 / 49.6 | element 8 |
| 14 | 2164.74 | d14 | air |  |
| 15 | 205.952 | 5.29 | 1.7725 / 49.6 | element 9 |
| 16 | -31.94 | 1.3 | 2.001 / 29.13 | element 10 |
| 17 | -68.181 | d17 | air |  |
| 18 | infinity | 0.15 | air | stop |
| 19 | 30.883 | 3.49 | 1.804 / 46.57 | element 11 |
| 20 | 64.208 | 3.15 | air |  |
| 21 | 36.409 | 5.74 | 1.90366 / 31.32 | element 12 |
| 22 | 17.515 | 5.17 | 1.497 / 81.54 | element 13 |
| 23 | 85.459 | 2.19 | air |  |
| 24 | 57.415 | 3.75 | 1.85478 / 24.8 | element 14 |
| 25 | -83.56 | 1 | 1.59551 / 39.24 | element 15 |
| 26 | 38.241 | 2.7 | air |  |
| 27 | -112.1 | 1 | 1.834 / 37.34 | element 16 |
| 28 | 47.109 | 4.82 | air |  |
| 29 | 320.608 | 2.55 | 1.91082 / 35.25 | element 17 |
| 30 | -85.737 | 0.15 | air |  |
| 31 | 60.025 | 6.78 | 1.48749 / 70.23 | element 18 |
| 32 | -24.456 | 1.4 | 1.91082 / 35.25 | element 19 |
| 33 | 116.866 | 4.72 | air |  |
| 34 | 89.543 | 4.42 | 1.70771 / 31.16 | element 20 |
| 35 | -78.496 | 59.42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.96 | mm | 0.288 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 59.42 | mm | 0.238 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 117.4 | mm | 0.47 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 59.42 | mm | 0.238 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 191.62 | mm | 0.766 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 59.42 | mm | 0.238 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
