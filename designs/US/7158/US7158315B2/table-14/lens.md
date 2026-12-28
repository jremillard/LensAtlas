# Zoom lens, 17 elements, 71.4 to 294 mm, f/4.07 to 5.8

- lens: US7158315B2/table-14
- source: US7158315B2
- example: Table 14, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 294
- f_number: 4.07 to 5.8
- half_field_deg: 11.26 to 2.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 71.4 to 294 mm at f/4.07 to 5.8, with a half field of
11.26 to 2.71 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d30 |
|---|---|---|---|---|---|---|
| 1 | 71.4 | 4.07 | 11.26 | 2.00494 | 29.7003 | 51.850967 |
| 2 | 134.91 | 4.21 | 5.86 | 36.17786 | 19.40726 | 54.134451 |
| 3 | 294 | 5.8 | 2.71 | 49.70524 | 2 | 80.850842 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 469.3093 | 3.4317 | 1.51633 / 64.14 | element 1 |
| 2 | -469.3093 | 15.5565 | air |  |
| 3 | 70.6717 | 2.5 | 1.761821 / 26.52 | element 2 |
| 4 | 47.9817 | 8.6474 | 1.48749 / 70.23 | element 3 |
| 5 | -513.7728 | d5 | air |  |
| 6 | -449.1622 | 1.4 | 1.772499 / 49.6 | element 4 |
| 7 | 121.4673 | 1.3256 | air |  |
| 8 | -170.8246 | 1.4 | 1.772499 / 49.6 | element 5 |
| 9 | 25.7253 | 4.1467 | 1.84666 / 23.78 | element 6 |
| 10 | 114.2679 | 2.1893 | air |  |
| 11 | -58.0505 | 1.4 | 1.772499 / 49.6 | element 7 |
| 12 | 427.6062 | d12 | air |  |
| 13 | 184.6338 | 3.0978 | 1.740999 / 52.64 | element 8 |
| 14 | -77.4294 | 0.2 | air |  |
| 15 | 60.532 | 6.2886 | 1.496999 / 81.54 | element 9 |
| 16 | -38.0057 | 1.4 | 1.800999 / 34.97 | element 10 |
| 17 | -2769.6388 | 0.2 | air |  |
| 18 | 29.4015 | 3.3326 | 1.603112 / 60.64 | element 11 |
| 19 | 65.7395 | 7.2941 | air |  |
| 20 | 48.4532 | 1.3 | 1.84666 / 23.78 | element 12 |
| 21 | 28.7258 | 4.3311 | 1.48749 / 70.23 | element 13 |
| 22 | -116.3213 | 1.4 | air |  |
| 23 | infinity | 3.6 | air | stop |
| 24 | 192.124 | 2.6534 | 1.805181 / 25.42 | element 14 |
| 25 | -39.8609 | 1.2 | 1.804398 / 39.58 | element 15 |
| 26 | 36.5 | 8.1971 | air |  |
| 27 | 74.0134 | 3.9109 | 1.688931 / 31.07 | element 16 |
| 28 | -49.3643 | 1.8413 | air |  |
| 29 | -22.3167 | 1.2 | 1.772499 / 49.6 | element 17 |
| 30 | -89.5841 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 134.91 | mm | 0.54 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
