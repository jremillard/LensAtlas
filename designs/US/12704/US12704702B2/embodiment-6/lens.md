# Zoom lens, 23 elements, 185 to 582 mm, f/5.15 to 6.48

- lens: US12704702B2/embodiment-6
- source: US12704702B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 23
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
the same". It has 23 elements with spherical surfaces only. The focal length is 185 to 582 mm at
f/5.15 to 6.48, with a half field of 6.67 to 2.13 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d26 | d31 | d34 | d38 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 185 | 5.15 | 6.67 | 10.53 | 44.08 | 51.92 | 3.28 | 4.67 | 4.82 | 18.43 |
| 2 | 300 | 5.7 | 4.12 | 27.85 | 26.76 | 32.56 | 2.17 | 6.48 | 3.94 | 37.97 |
| 3 | 582 | 6.48 | 2.13 | 47.53 | 7.08 | 1.4 | 1.72 | 2.1 | 17.83 | 60.08 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 185.136 | 10.53 | 1.48749 / 70.2 | element 1 |
| 2 | -468.666 | 11.5 | air |  |
| 3 | 135.136 | 9.87 | 1.43387 / 95.1 | element 2 |
| 4 | -1482.456 | 2 | 1.738 / 32.3 | element 3 |
| 5 | 678.705 | d5 | air |  |
| 6 | 92.605 | 1.65 | 1.72916 / 54.7 | element 4 |
| 7 | 72.502 | 6.83 | air |  |
| 8 | -214.838 | 1.65 | 1.72916 / 54.7 | element 5 |
| 9 | 65.101 | 5.45 | 1.84666 / 23.8 | element 6 |
| 10 | 200.453 | d10 | air |  |
| 11 | -134.322 | 1.8 | 1.90366 / 31.3 | element 7 |
| 12 | 564.979 | d12 | air |  |
| 13 | 113.99 | 7.71 | 1.497 / 81.5 | element 8 |
| 14 | -141.886 | 0.15 | air |  |
| 15 | 82.813 | 7.03 | 1.497 / 81.5 | element 9 |
| 16 | -447.028 | 0.2 | air |  |
| 17 | 55.599 | 9.22 | 1.497 / 81.5 | element 10 |
| 18 | -176.696 | 1.5 | 1.83481 / 42.7 | element 11 |
| 19 | 115.041 | 4.92 | air |  |
| 20 | infinity | 20.19 | air | stop |
| 21 | 78.019 | 6.51 | 1.85478 / 24.8 | element 12 |
| 22 | -47.199 | 1.4 | 2.001 / 29.1 | element 13 |
| 23 | 33.91 | 4.96 | air |  |
| 24 | 50.532 | 1.4 | 2.00069 / 25.5 | element 14 |
| 25 | 31.163 | 5.54 | 1.673 / 38.3 | element 15 |
| 26 | -644.614 | d26 | air |  |
| 27 | 41.737 | 6.53 | 1.6134 / 44.3 | element 16 |
| 28 | -54.673 | 0.2 | air |  |
| 29 | -122.333 | 1.2 | 1.804 / 46.5 | element 17 |
| 30 | 30.744 | 3.56 | 1.72047 / 34.7 | element 18 |
| 31 | 151.153 | d31 | air |  |
| 32 | 165.525 | 1.58 | 1.717 / 47.9 | element 19 |
| 33 | -479.514 | 1.2 | 1.59282 / 68.6 | element 20 |
| 34 | 36.614 | d34 | air |  |
| 35 | 502.145 | 2.05 | 1.66565 / 35.6 | element 21 |
| 36 | -56.738 | 5.63 | air |  |
| 37 | -42.218 | 1.3 | 1.816 / 46.6 | element 22 |
| 38 | 59.727 | d38 | air |  |
| 39 | -400.292 | 4.5 | 1.738 / 32.3 | element 23 |
| 40 | -67 | 40.4 | air |  |
| 41 | infinity | 1.3 | 1.544 / 66.3 |  |
| 42 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 185 | mm | 0.74 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 42.04 | mm | 0.168 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 300 | mm | 1.2 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 42.04 | mm | 0.168 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 582 | mm | 2.33 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 42.04 | mm | 0.291 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
