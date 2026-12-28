# Zoom lens, 14 elements, 4.83 to 94.28 mm, f/1.66 to 2.88

- lens: US8630045B2/example-4
- source: US8630045B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.83 to 94.28
- f_number: 1.66 to 2.88
- half_field_deg: 34.9 to 1.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements with spherical surfaces only. The focal length is 4.83 to 94.28 mm at f/1.66 to 2.88, with
a half field of 34.9 to 1.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d15 | d20 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 4.83 | 1.66 | 34.9 | 0.9 | 47.64 | 19.62 | 8.75 |
| 2 | 94.28 | 2.88 | 1.9 | 45.64 | 2.9 | 22.6 | 5.77 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 211.1338 | 2 | 1.805181 / 25.42 | element 1 |
| 2 | 61.7034 | 3.25 | air |  |
| 3 | 161.8932 | 5 | 1.48749 / 70.23 | element 2 |
| 4 | -382.3715 | 0.01 | air |  |
| 5 | 77.9088 | 5 | 1.496999 / 81.54 | element 3 |
| 6 | -492.2882 | 0.17 | air |  |
| 7 | 42.4463 | 6 | 1.622992 / 58.16 | element 4 |
| 8 | 332.0792 | d8 | air |  |
| 9 | 97.0846 | 0.8 | 1.882997 / 40.76 | element 5 |
| 10 | 9.5239 | 4.2 | air |  |
| 11 | -37.046 | 0.7 | 1.834807 / 42.71 | element 6 |
| 12 | 33.6906 | 0.2 | air |  |
| 13 | 18.4461 | 3.81 | 1.808095 / 22.76 | element 7 |
| 14 | -35.3258 | 0.75 | 1.903658 / 31.32 | element 8 |
| 15 | -234.2352 | d15 | air |  |
| 16 | infinity | 3.5 | air | stop |
| 17 | -382.0524 | 2 | 1.688931 / 31.07 | element 9 |
| 18 | -35.0005 | 3.49 | air |  |
| 19 | -15.5916 | 0.8 | 1.882997 / 40.76 | element 10 |
| 20 | -19.3499 | d20 | air |  |
| 21 | -362.3125 | 2.8 | 1.712995 / 53.87 | element 11 |
| 22 | -27.3851 | 0.1 | air |  |
| 23 | 33.8792 | 4.21 | 1.496999 / 81.54 | element 12 |
| 24 | -34.1547 | 0.8 | 1.92286 / 20.88 | element 13 |
| 25 | 1688.4348 | 0.1 | air |  |
| 26 | 27.1698 | 3.2 | 1.622992 / 58.16 | element 14 |
| 27 | 125.9499 | d27 | air |  |
| 28 | infinity | 12.8 | 1.701546 / 41.1 |  |
| 29 | infinity | 3.55 | 1.516798 / 64.2 |  |
| 30 | infinity | 2.19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.83 | mm | 0.0193 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 94.28 | mm | 0.377 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
