# Zoom lens, 26 elements, 70 to 210 mm, f/2.5 to 3

- lens: US11899191B2/example-8
- source: US11899191B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 26
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70 to 210
- f_number: 2.5 to 3
- half_field_deg: 17.17 to 5.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
26 elements with spherical surfaces only. The focal length is 70 to 210 mm at f/2.5 to 3, with a
half field of 17.17 to 5.88 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d14 | d22 | d27 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 70 | 2.5 | 17.17 | 0.99 | 43.31 | 19.85 | 17.89 |
| 2 | 170 | 2.5 | 7.25 | 54.52 | 14.21 | 1.5 | 11.82 |
| 3 | 210 | 3 | 5.88 | 61.9 | 1.73 | 7.44 | 10.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 345.108 | 6.56 | 1.6727 / 32.1 | element 1 |
| 2 | -302.313 | 1.15 | air |  |
| 3 | 4168.195 | 3 | 1.883 / 40.8 | element 2 |
| 4 | 166.642 | 33.02 | air |  |
| 5 | -113.636 | 2.4 | 1.883 / 40.8 | element 3 |
| 6 | 180.296 | 5.87 | 1.85478 / 24.8 | element 4 |
| 7 | -592.171 | 0.99 | air |  |
| 8 | 10229.264 | 6.87 | 1.6779 / 55.3 | element 5 |
| 9 | -122.47 | 0.2 | air |  |
| 10 | 351.085 | 2.5 | 1.84666 / 23.8 | element 6 |
| 11 | 81.821 | 11.61 | 1.59522 / 67.7 | element 7 |
| 12 | -437.572 | 0.19 | air |  |
| 13 | 83.687 | 7.66 | 1.76385 / 48.5 | element 8 |
| 14 | 309.486 | d14 | air |  |
| 15 | 112.651 | 5.24 | 1.71736 / 29.5 | element 9 |
| 16 | -137.792 | 0.91 | 1.437 / 95.1 | element 10 |
| 17 | 136.937 | 2.29 | air |  |
| 18 | -1533.471 | 0.81 | 1.804 / 46.5 | element 11 |
| 19 | 32.466 | 4.61 | 1.80518 / 25.5 | element 12 |
| 20 | 67.289 | 6.04 | air |  |
| 21 | -69.664 | 1 | 1.90043 / 37.4 | element 13 |
| 22 | 248.613 | d22 | air |  |
| 23 | 344.398 | 3.71 | 1.8485 / 43.8 | element 14 |
| 24 | -131.448 | 0.12 | air |  |
| 25 | -871.049 | 3.75 | 1.53775 / 74.7 | element 15 |
| 26 | -102.32 | 1.31 | 1.84666 / 23.8 | element 16 |
| 27 | -309.425 | d27 | air |  |
| 28 | infinity | 0.2 | air | stop |
| 29 | 412.844 | 3.01 | 1.56883 / 56 | element 17 |
| 30 | -307.157 | 0.12 | air |  |
| 31 | 48.293 | 12.01 | 1.53775 / 74.7 | element 18 |
| 32 | -55.411 | 0.8 | 1.90043 / 37.4 | element 19 |
| 33 | 163.637 | d33 | air |  |
| 34 | 102.513 | 1.2 | 1.59282 / 68.6 | element 20 |
| 35 | 76.694 | 7.4 | 1.5927 / 35.3 | element 21 |
| 36 | -77.76 | 0.12 | air |  |
| 37 | 43.099 | 9.21 | 1.53775 / 74.7 | element 22 |
| 38 | -3725.697 | 0.7 | 1.8707 / 40.7 | element 23 |
| 39 | 35.95 | 5.37 | air |  |
| 40 | 97.786 | 4.82 | 1.5186 / 69.9 | element 24 |
| 41 | -103.856 | 13.69 | air |  |
| 42 | -32.791 | 0.81 | 1.55032 / 75.5 | element 25 |
| 43 | 145.479 | 2.5 | 1.84666 / 23.8 | element 26 |
| 44 | -401.05 | 43.21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70 | mm | 0.28 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.21 | mm | 0.173 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 170 | mm | 0.68 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.21 | mm | 0.173 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 210 | mm | 0.84 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.21 | mm | 0.173 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
