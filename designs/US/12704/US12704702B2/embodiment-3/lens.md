# Zoom lens, 22 elements, 185 to 582 mm, f/5.15 to 6.48

- lens: US12704702B2/embodiment-3
- source: US12704702B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 185 to 582
- f_number: 5.15 to 6.48
- half_field_deg: 6.67 to 2.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, and imaging apparatus including
the same". It has 22 elements with spherical surfaces only. The focal length is 185 to 582 mm at
f/5.15 to 6.48, with a half field of 6.67 to 2.13 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d5 | d10 | d29 | d32 | d36 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 185 | 5.15 | 6.67 | 23.56 | 3.7 | 93.66 | 8.19 | 7.24 | 16.11 |
| 2 | 300 | 5.7 | 4.12 | 30.24 | 23.66 | 54.53 | 9.09 | 4.2 | 30.75 |
| 3 | 582 | 6.48 | 2.13 | 34.26 | 44.96 | 1.4 | 2.1 | 11.25 | 58.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171.183 | 11.8 | 1.48749 / 70.2 | element 1 |
| 2 | -365.868 | d2 | air |  |
| 3 | 156.403 | 10.88 | 1.43875 / 94.7 | element 2 |
| 4 | -174.417 | 2 | 1.72047 / 34.7 | element 3 |
| 5 | 1520.907 | d5 | air |  |
| 6 | 1457.41 | 1.65 | 1.72916 / 54.7 | element 4 |
| 7 | 90.618 | 6.26 | air |  |
| 8 | -116.957 | 1.65 | 1.61997 / 63.9 | element 5 |
| 9 | 101.643 | 3.39 | 1.963 / 24.1 | element 6 |
| 10 | 341.95 | d10 | air |  |
| 11 | 80.016 | 7.53 | 1.437 / 95.1 | element 7 |
| 12 | -251.597 | 0.15 | air |  |
| 13 | 75.326 | 5.81 | 1.497 / 81.5 | element 8 |
| 14 | 1255.391 | 0.2 | air |  |
| 15 | 56.201 | 7.88 | 1.497 / 81.5 | element 9 |
| 16 | -237.07 | 1.5 | 1.804 / 46.5 | element 10 |
| 17 | 107.504 | 11.75 | air |  |
| 18 | infinity | 13.02 | air | stop |
| 19 | 121.14 | 4.48 | 1.84666 / 23.8 | element 11 |
| 20 | -53.408 | 1.4 | 2.001 / 29.1 | element 12 |
| 21 | 34.485 | 4.2 | air |  |
| 22 | 49.075 | 1.4 | 2.0509 / 26.9 | element 13 |
| 23 | 31.559 | 6 | 1.65412 / 39.7 | element 14 |
| 24 | -384.167 | 3.57 | air |  |
| 25 | 41.062 | 5.54 | 1.60342 / 38 | element 15 |
| 26 | -56.35 | 0.2 | air |  |
| 27 | -111.876 | 1.2 | 1.90366 / 31.3 | element 16 |
| 28 | 33.303 | 4.68 | 1.77047 / 29.7 | element 17 |
| 29 | -705.298 | d29 | air |  |
| 30 | 115.786 | 1.9 | 1.6134 / 44.3 | element 18 |
| 31 | -722.133 | 1.1 | 1.59282 / 68.6 | element 19 |
| 32 | 31.234 | d32 | air |  |
| 33 | -166.953 | 1.81 | 1.73037 / 32.2 | element 20 |
| 34 | -49.201 | 6.18 | air |  |
| 35 | -38.662 | 1.3 | 1.7725 / 49.6 | element 21 |
| 36 | 85.508 | d36 | air |  |
| 37 | 2295.727 | 4.64 | 1.66565 / 35.6 | element 22 |
| 38 | -76.977 | 40.37 | air |  |
| 39 | infinity | 1.3 | 1.51633 / 64.1 |  |
| 40 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 185 | mm | 0.74 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 42.03 | mm | 0.168 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 300 | mm | 1.2 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 42.03 | mm | 0.168 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 582 | mm | 2.33 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 42.03 | mm | 0.291 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
