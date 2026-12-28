# Zoom lens, 20 elements, 72.09 to 194.61 mm, f/4.1

- lens: US10895714B2/table-4
- source: US10895714B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.09 to 194.61
- f_number: 4.1
- half_field_deg: 16.71 to 6.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Optical system and optical apparatus
including the same". It has 20 elements with spherical surfaces only. The focal length is 72.09 to
194.61 mm at f/4.1, with a half field of 16.71 to 6.34 degrees. The table gives 3 positions.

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
| 1 | 72.09 | 4.1 | 16.71 | 1.94 | 27.29 | 13.37 |
| 2 | 118.86 | 4.1 | 10.32 | 22.95 | 17.4 | 2.25 |
| 3 | 194.61 | 4.1 | 6.34 | 35.85 | 1 | 5.75 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.851 | 3.33 | 1.48749 / 70.23 | element 1 |
| 2 | 315.461 | 12.15 | air |  |
| 3 | 95.307 | 2.1 | 1.66565 / 35.64 | element 2 |
| 4 | 49.107 | 6.4 | 1.497 / 81.54 | element 3 |
| 5 | 307.76 | 0.15 | air |  |
| 6 | 75.771 | 4.96 | 1.43875 / 94.66 | element 4 |
| 7 | -948.148 | d7 | air |  |
| 8 | -392.683 | 1.1 | 1.91082 / 35.25 | element 5 |
| 9 | 38.248 | 4.53 | air |  |
| 10 | -48.536 | 1.15 | 1.48749 / 70.23 | element 6 |
| 11 | 44.085 | 4.32 | 1.84666 / 23.78 | element 7 |
| 12 | -106.227 | 0.71 | air |  |
| 13 | -60.502 | 1.15 | 1.7725 / 49.6 | element 8 |
| 14 | 2593.264 | d14 | air |  |
| 15 | 206.75 | 5.29 | 1.7725 / 49.6 | element 9 |
| 16 | -31.897 | 1.3 | 2.001 / 29.13 | element 10 |
| 17 | -67.197 | d17 | air |  |
| 18 | infinity | 0.15 | air | stop |
| 19 | 30.956 | 3.5 | 1.804 / 46.57 | element 11 |
| 20 | 64.686 | 3.33 | air |  |
| 21 | 36.964 | 5.7 | 1.90366 / 31.32 | element 12 |
| 22 | 17.578 | 4.95 | 1.497 / 81.54 | element 13 |
| 23 | 78.241 | 3.99 | air |  |
| 24 | 59.13 | 3.78 | 1.85478 / 24.8 | element 14 |
| 25 | -67.372 | 1 | 1.59551 / 39.24 | element 15 |
| 26 | 40.858 | 2.22 | air |  |
| 27 | -100.615 | 1 | 1.834 / 37.34 | element 16 |
| 28 | 44.661 | 2.37 | air |  |
| 29 | 110.296 | 2.82 | 1.91082 / 35.25 | element 17 |
| 30 | -88.626 | 0.15 | air |  |
| 31 | 61.598 | 6.2 | 1.48749 / 70.23 | element 18 |
| 32 | -24.988 | 1.4 | 1.91082 / 35.25 | element 19 |
| 33 | 87.005 | 8.48 | air |  |
| 34 | 82.28 | 4.73 | 1.6398 / 36.2 | element 20 |
| 35 | -80.687 | 56.43 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.09 | mm | 0.288 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 56.43 | mm | 0.226 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 118.86 | mm | 0.475 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.43 | mm | 0.226 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 194.61 | mm | 0.778 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.43 | mm | 0.226 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
