# Zoom lens, 23 elements, 204 to 682.5 mm, f/5.15 to 7.65

- lens: US12704702B2/embodiment-4
- source: US12704702B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 204 to 682.5
- f_number: 5.15 to 7.65
- half_field_deg: 6.05 to 1.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, and imaging apparatus including
the same". It has 23 elements with spherical surfaces only. The focal length is 204 to 682.5 mm at
f/5.15 to 7.65, with a half field of 6.05 to 1.82 degrees. The table gives 3 positions.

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
| 1 | 204 | 5.15 | 6.05 | 19.84 | 36.84 | 56.48 | 2.89 | 7.57 | 3.62 | 18.59 |
| 2 | 300 | 5.7 | 4.12 | 32.4 | 24.28 | 41.63 | 2.11 | 8.28 | 3.62 | 33.5 |
| 3 | 682.5 | 7.65 | 1.82 | 51.33 | 5.35 | 1.4 | 1.94 | 2.1 | 27.83 | 55.88 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.077 | 11.31 | 1.48749 / 70.2 | element 1 |
| 2 | -509.174 | 21.59 | air |  |
| 3 | 125.655 | 11.09 | 1.43387 / 95.1 | element 2 |
| 4 | -391.341 | 2 | 1.66565 / 35.6 | element 3 |
| 5 | 465.93 | d5 | air |  |
| 6 | 110.08 | 1.65 | 1.61997 / 63.9 | element 4 |
| 7 | 67.228 | 6.32 | air |  |
| 8 | -142.124 | 1.65 | 1.72916 / 54.7 | element 5 |
| 9 | 68.545 | 4.91 | 1.84666 / 23.8 | element 6 |
| 10 | 321.092 | d10 | air |  |
| 11 | -171.311 | 1.8 | 1.90366 / 31.3 | element 7 |
| 12 | 463.335 | d12 | air |  |
| 13 | 92.51 | 7.28 | 1.497 / 81.5 | element 8 |
| 14 | -162.381 | 0.15 | air |  |
| 15 | 77.224 | 6.55 | 1.497 / 81.5 | element 9 |
| 16 | -436.402 | 0.2 | air |  |
| 17 | 54.618 | 8.24 | 1.497 / 81.5 | element 10 |
| 18 | -160.002 | 1.5 | 1.83481 / 42.7 | element 11 |
| 19 | 104.805 | 4.75 | air |  |
| 20 | infinity | 18 | air | stop |
| 21 | 81.974 | 6.01 | 1.85478 / 24.8 | element 12 |
| 22 | -41.584 | 1.4 | 2.001 / 29.1 | element 13 |
| 23 | 33.797 | 4.92 | air |  |
| 24 | 50.482 | 1.4 | 2.00069 / 25.5 | element 14 |
| 25 | 31.689 | 4.85 | 1.65412 / 39.7 | element 15 |
| 26 | -523.338 | d26 | air |  |
| 27 | 41.853 | 6.12 | 1.54814 / 45.8 | element 16 |
| 28 | -47.351 | 0.2 | air |  |
| 29 | -94.947 | 1.2 | 1.6968 / 55.5 | element 17 |
| 30 | 26.092 | 3.8 | 1.65412 / 39.7 | element 18 |
| 31 | 138.243 | d31 | air |  |
| 32 | 145.141 | 1.8 | 1.6134 / 44.3 | element 19 |
| 33 | -188.51 | 1.2 | 1.59282 / 68.6 | element 20 |
| 34 | 38.372 | d34 | air |  |
| 35 | 335.097 | 2.31 | 1.6134 / 44.3 | element 21 |
| 36 | -45.404 | 4.4 | air |  |
| 37 | -36.559 | 1.3 | 1.7725 / 49.6 | element 22 |
| 38 | 60.896 | d38 | air |  |
| 39 | -181.598 | 4.14 | 1.738 / 32.3 | element 23 |
| 40 | -57.611 | 43.05 | air |  |
| 41 | infinity | 1.3 | 1.51633 / 64.1 |  |
| 42 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 204 | mm | 0.816 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 44.71 | mm | 0.179 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 300 | mm | 1.2 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 44.71 | mm | 0.179 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 682.5 | mm | 2.73 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 44.71 | mm | 0.341 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
