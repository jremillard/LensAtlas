# Zoom lens, 13 elements, 40.79 to 146.73 mm, f/4.08 to 5.71

- lens: US8331035B2/example-6
- source: US8331035B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.79 to 146.73
- f_number: 4.08 to 5.71
- half_field_deg: 15.7 to 4.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup apparatus". It has 13 elements with
spherical surfaces only. The focal length is 40.79 to 146.73 mm at f/4.08 to 5.71, with a half field
of 15.7 to 4.29 degrees. The table gives 3 positions.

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
| 1 | 40.79 | 4.08 | 15.695 | 3.01 | 17.62 | 9.07 | 17.35 |
| 2 | 77.52 | 4.39 | 8.11 | 33.2 | 5.12 | 12.21 | 20.99 |
| 3 | 146.73 | 5.71 | 4.29 | 59.24 | 1 | 0.9 | 45.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.056 | 5.1 | 1.48749 / 70.23 | element 1 |
| 2 | -87.248 | 2.1 | 1.80518 / 25.42 | element 2 |
| 3 | -165.805 | d3 | air |  |
| 4 | 74.072 | 1.85 | 1.72916 / 54.68 | element 3 |
| 5 | 16.441 | 1.23 | air |  |
| 6 | 17.163 | 2.89 | 1.84666 / 23.78 | element 4 |
| 7 | 28.867 | 2.14 | air |  |
| 8 | -32.491 | 1 | 1.713 / 53.87 | element 5 |
| 9 | -346.978 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 35.659 | 2.63 | 1.51633 / 64.14 | element 6 |
| 12 | -73.225 | 0.14 | air |  |
| 13 | 19.262 | 3.98 | 1.48749 / 70.23 | element 7 |
| 14 | -49.611 | 1 | 1.90366 / 31.32 | element 8 |
| 15 | 349.277 | 7.39 | air |  |
| 16 | -117.449 | 1.8 | 1.834 / 37.16 | element 9 |
| 17 | 20.564 | 2.08 | air |  |
| 18 | 108.019 | 2.45 | 1.51633 / 64.14 | element 10 |
| 19 | -30.167 | 0.15 | air |  |
| 20 | 23.731 | 2.7 | 1.60311 / 60.64 | element 11 |
| 21 | -212.968 | d21 | air |  |
| 22 | -39.959 | 1.11 | 1.63387 / 23.38 | element 12 |
| 23 | -23.383 | 4.19 | air |  |
| 24 | -20.354 | 1 | 1.57099 / 50.8 | element 13 |
| 25 | 164.625 | d25 | air |  |
| 26 | infinity | 4.7 | 1.51633 / 64.14 |  |
| 27 | infinity | 1.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.79 | mm | 0.163 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 77.52 | mm | 0.31 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 146.73 | mm | 0.587 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
