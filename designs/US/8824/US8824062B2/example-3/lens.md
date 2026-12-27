# Zoom lens, 21 elements, 7.99 to 138.29 mm, f/1.85 to 2.57

- lens: US8824062B2/example-3
- source: US8824062B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.99 to 138.29
- f_number: 1.85 to 2.57
- half_field_deg: 36.1 to 2.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 21
elements with spherical surfaces only. The focal length is 7.99 to 138.29 mm at f/1.85 to 2.57, with
a half field of 36.1 to 2.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d19 | d22 |
|---|---|---|---|---|---|---|
| 1 | 7.99 | 1.85 | 36.1 | 0.76 | 47.57 | 7.07 |
| 2 | 33.23 | 1.85 | 9.06 | 33.7 | 9.92 | 11.78 |
| 3 | 138.29 | 2.57 | 2.245 | 47.15 | 6.96 | 1.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73931.7835 | 1.85 | 1.72825 / 28.5 | element 1 |
| 2 | 73.566 | 11.254 | air |  |
| 3 | 105.9394 | 10.782 | 1.433871 / 95.2 | element 2 |
| 4 | -256.3628 | 7.322 | air |  |
| 5 | 76.6528 | 15.044 | 1.433871 / 95.2 | element 3 |
| 6 | -138.5098 | 0.12 | air |  |
| 7 | 47.3994 | 6.135 | 1.729157 / 54.7 | element 4 |
| 8 | 96.5029 | d8 | air |  |
| 9 | 52.82 | 0.8 | 2.0033 / 28.3 | element 5 |
| 10 | 13.3169 | 4.831 | air |  |
| 11 | -49.2531 | 0.8 | 1.882997 / 40.8 | element 6 |
| 12 | 44.2249 | 0 | air |  |
| 13 | 44.2249 | 5.975 | 1.808095 / 22.8 | element 7 |
| 14 | -14.9706 | 0.8 | 1.834807 / 42.7 | element 8 |
| 15 | 75.2016 | 0.151 | air |  |
| 16 | 29.3858 | 4.324 | 1.669979 / 39.3 | element 9 |
| 17 | -32.56 | 0 | air |  |
| 18 | -32.56 | 0.8 | 1.882997 / 40.8 | element 10 |
| 19 | -266.4241 | d19 | air |  |
| 20 | -28.0676 | 2.949 | 1.846609 / 23.8 | element 11 |
| 21 | -16.3517 | 0.8 | 1.816 / 46.6 | element 12 |
| 22 | -183.2018 | d22 | air |  |
| 23 | infinity | 1.683 | air | stop |
| 24 | -1092.8889 | 3.511 | 1.816 / 46.6 | element 13 |
| 25 | -41.2137 | 0.12 | air |  |
| 26 | 61.6009 | 6.659 | 1.51633 / 64.1 | element 14 |
| 27 | -29.5692 | 1.2 | 1.882997 / 40.8 | element 15 |
| 28 | -98.0549 | 34.66 | air |  |
| 29 | -137.1313 | 3.741 | 1.517417 / 52.4 | element 16 |
| 30 | -35.9861 | 2.91 | air |  |
| 31 | 35.5118 | 4.691 | 1.48749 / 70.2 | element 17 |
| 32 | -1651.5867 | 1.2 | 1.8061 / 33.3 | element 18 |
| 33 | 24.64 | 0.801 | air |  |
| 34 | 23.9799 | 8.707 | 1.496999 / 81.5 | element 19 |
| 35 | -25.291 | 1.2 | 1.882997 / 40.8 | element 20 |
| 36 | -138.8889 | 0.12 | air |  |
| 37 | 51.3415 | 4.064 | 1.595509 / 39.2 | element 21 |
| 38 | -107.2742 | 0 | air |  |
| 39 | infinity | 33 | 1.608589 / 46.4 |  |
| 40 | infinity | 13.2 | 1.516329 / 64.1 |  |
| 41 | infinity | 10.402 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.99 | mm | 0.032 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 33.23 | mm | 0.133 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 138.29 | mm | 0.553 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
