# Zoom lens, 14 elements, 4.58 to 89.25 mm, f/1.95 to 2.88

- lens: US8630045B2/example-3
- source: US8630045B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.58 to 89.25
- f_number: 1.95 to 2.88
- half_field_deg: 36.6 to 2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements with spherical surfaces only. The focal length is 4.58 to 89.25 mm at f/1.95 to 2.88, with
a half field of 36.6 to 2 degrees. The table gives 2 positions.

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
| 1 | 4.58 | 1.95 | 36.6 | 0.9 | 50.38 | 15.72 | 7.86 |
| 2 | 89.25 | 2.88 | 2 | 48.38 | 2.9 | 16.05 | 7.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 330.2428 | 2.5 | 1.805181 / 25.42 | element 1 |
| 2 | 61.4774 | 4 | air |  |
| 3 | 146.4821 | 4.5 | 1.48749 / 70.23 | element 2 |
| 4 | -684.6452 | 0.2 | air |  |
| 5 | 107.3772 | 6 | 1.496999 / 81.54 | element 3 |
| 6 | -221.4854 | 0.2 | air |  |
| 7 | 47.5 | 6.5 | 1.712995 / 53.87 | element 4 |
| 8 | 758.7485 | d8 | air |  |
| 9 | 85.8549 | 0.8 | 1.882997 / 40.76 | element 5 |
| 10 | 9.2454 | 4.5 | air |  |
| 11 | -39.9564 | 0.7 | 1.834807 / 42.71 | element 6 |
| 12 | 30.8895 | 0.2 | air |  |
| 13 | 17.3949 | 3.81 | 1.808095 / 22.76 | element 7 |
| 14 | -38.7563 | 0.75 | 1.834807 / 42.71 | element 8 |
| 15 | 769.9194 | d15 | air |  |
| 16 | infinity | 3.5 | air | stop |
| 17 | 75.704 | 2 | 1.84666 / 23.78 | element 9 |
| 18 | -99.553 | 2.07 | air |  |
| 19 | -17.7979 | 0.8 | 2.000694 / 25.46 | element 10 |
| 20 | -22.1112 | d20 | air |  |
| 21 | 35.05 | 3 | 1.603112 / 60.64 | element 11 |
| 22 | -52.3421 | 0.1 | air |  |
| 23 | 25.1829 | 0.8 | 1.84666 / 23.78 | element 12 |
| 24 | 12.4429 | 4.21 | 1.496999 / 81.54 | element 13 |
| 25 | 339.9522 | 0.1 | air |  |
| 26 | 38.8547 | 3 | 1.754999 / 52.32 | element 14 |
| 27 | 76.6615 | d27 | air |  |
| 28 | infinity | 12.8 | 1.701546 / 41.1 |  |
| 29 | infinity | 3.55 | 1.516798 / 64.2 |  |
| 30 | infinity | 2.21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.58 | mm | 0.0183 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 89.25 | mm | 0.357 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
