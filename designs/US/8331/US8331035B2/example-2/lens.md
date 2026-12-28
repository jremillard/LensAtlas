# Zoom lens, 13 elements, 40.91 to 146.95 mm, f/4.08 to 5.71

- lens: US8331035B2/example-2
- source: US8331035B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.91 to 146.95
- f_number: 4.08 to 5.71
- half_field_deg: 15.62 to 4.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup apparatus". It has 13 elements with
spherical surfaces only. The focal length is 40.91 to 146.95 mm at f/4.08 to 5.71, with a half field
of 15.62 to 4.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d21 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 40.91 | 4.08 | 15.625 | 0.9 | 17.62 | 10.09 | 17.1 |
| 2 | 77.49 | 4.39 | 8.075 | 36.13 | 5.12 | 10.77 | 20.3 |
| 3 | 146.95 | 5.71 | 4.27 | 56.5 | 1 | 1.39 | 44.85 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.255 | 5.1 | 1.48749 / 70.23 | element 1 |
| 2 | -86.712 | 2.1 | 1.80518 / 25.42 | element 2 |
| 3 | -162.511 | d3 | air |  |
| 4 | 3399.854 | 1 | 1.72916 / 54.68 | element 3 |
| 5 | 17.987 | 1.15 | air |  |
| 6 | 19.203 | 2.25 | 1.84666 / 23.78 | element 4 |
| 7 | 37.086 | 1.61 | air |  |
| 8 | -34.84 | 1 | 1.713 / 53.87 | element 5 |
| 9 | -84.392 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 46.995 | 2.38 | 1.51633 / 64.14 | element 6 |
| 12 | -59.183 | 0.28 | air |  |
| 13 | 22.545 | 4.06 | 1.48749 / 70.23 | element 7 |
| 14 | -41.326 | 1 | 1.90366 / 31.32 | element 8 |
| 15 | 782.855 | 9.42 | air |  |
| 16 | -87.571 | 1.8 | 1.834 / 37.16 | element 9 |
| 17 | 26.47 | 3.1 | air |  |
| 18 | 100.099 | 2.6 | 1.51633 / 64.14 | element 10 |
| 19 | -28.402 | 0.15 | air |  |
| 20 | 28.981 | 2.55 | 1.60311 / 60.64 | element 11 |
| 21 | -101.096 | d21 | air |  |
| 22 | -45.486 | 0.59 | 1.63387 / 23.38 | element 12 |
| 23 | -26.259 | 4.47 | air |  |
| 24 | -22.469 | 1 | 1.57099 / 50.8 | element 13 |
| 25 | 51.356 | d25 | air |  |
| 26 | infinity | 4.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.91 | mm | 0.164 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 77.49 | mm | 0.31 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 146.95 | mm | 0.588 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
