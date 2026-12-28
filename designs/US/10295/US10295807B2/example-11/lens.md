# Zoom lens, 14 elements, 12.755 to 735.335 mm, f/3.89 to 7.51

- lens: US10295807B2/example-11
- source: US10295807B2
- example: Example 11, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.755 to 735.335
- f_number: 3.89 to 7.51
- half_field_deg: 20.5 to 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements with spherical surfaces only. The focal length is 12.755 to 735.335 mm at f/3.89 to 7.51,
with a half field of 20.5 to 0.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 | d18 |
|---|---|---|---|---|---|---|
| 1 | 12.755 | 3.89 | 20.5 | 3.353 | 197.32 | 2.69 |
| 2 | 80.549 | 4.65 | 3.3 | 90.765 | 90.588 | 22.011 |
| 3 | 735.335 | 7.51 | 0.4 | 124.753 | 4.009 | 74.601 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 152.99867 | 5.045 | 1.603 / 65.44 | element 1 |
| 2 | 118.52506 | 16.094 | 1.43875 / 94.94 | element 2 |
| 3 | -279.64991 | 3.911 | air |  |
| 4 | 121.55702 | 11.839 | 1.43875 / 94.94 | element 3 |
| 5 | infinity | 2.302 | air |  |
| 6 | -533.75176 | 4 | 1.72047 / 34.71 | element 4 |
| 7 | 490.51125 | d7 | air |  |
| 8 | 183.01113 | 1 | 2.001 / 29.13 | element 5 |
| 9 | 33.88346 | 2.478 | 1.92286 / 20.88 | element 6 |
| 10 | 44.86951 | 5.186 | air |  |
| 11 | -36.83072 | 3.456 | 1.95906 / 17.47 | element 7 |
| 12 | -22.62341 | 1.02 | 1.7725 / 49.6 | element 8 |
| 13 | 308.41883 | d13 | air |  |
| 14 | 83.16488 | 2.786 | 1.618 / 63.33 | element 9 |
| 15 | -109.6059 | 0.1 | air |  |
| 16 | 53.66158 | 3.621 | 1.90366 / 31.31 | element 10 |
| 17 | 26.29923 | 4.297 | 1.618 / 63.33 | element 11 |
| 18 | 621.66934 | d18 | air |  |
| 19 | infinity | 3.378 | air | stop |
| 20 | -53.25428 | 1.779 | 1.5168 / 64.2 | element 12 |
| 21 | -347.2237 | 31.685 | air |  |
| 22 | 317.29896 | 2.463 | 1.5168 / 64.2 | element 13 |
| 23 | -40.3745 | 0.758 | air |  |
| 24 | 14.97223 | 1.467 | 1.83481 / 42.72 | element 14 |
| 25 | 12.759 | 20 | air |  |
| 26 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 27 | infinity | 18.794 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.755 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 80.549 | mm | 0.322 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 735.335 | mm | 2.94 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
