# Zoom lens, 23 elements, 205 to 390 mm, f/4.1

- lens: US11860348B2/example-4
- source: US11860348B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 205 to 390
- f_number: 4.1
- half_field_deg: 6.02 to 3.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens". It has 23 elements with spherical
surfaces only. The focal length is 205 to 390 mm at f/4.1, with a half field of 6.02 to 3.18
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d10 | d14 | d32 | d36 |
|---|---|---|---|---|---|---|---|---|
| 1 | 205 | 4.1 | 6.02 | 1 | 11.89 | 55.8 | 3.72 | 66.27 |
| 2 | 282.75 | 4.1 | 4.38 | 34.37 | 6.28 | 28.04 | 4.3 | 65.69 |
| 3 | 390 | 4.1 | 3.18 | 66.02 | 1.67 | 1 | 1 | 68.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 192.768 | 10.01 | 1.59349 / 67 | element 1 |
| 2 | -565.95 | 29.08 | air |  |
| 3 | 130.79 | 11.87 | 1.43387 / 95.1 | element 2 |
| 4 | -249.363 | 0.61 | air |  |
| 5 | -240.07 | 2.4 | 1.6134 / 44.3 | element 3 |
| 6 | 161.424 | d6 | air |  |
| 7 | 102.744 | 2.4 | 1.755 / 52.3 | element 4 |
| 8 | 62.69 | 8.3 | air |  |
| 9 | -137.352 | 2 | 1.59282 / 68.6 | element 5 |
| 10 | 356.484 | d10 | air |  |
| 11 | 103.405 | 3.92 | 1.85478 / 24.8 | element 6 |
| 12 | 374.851 | 2.78 | air |  |
| 13 | -205.18 | 2 | 1.59282 / 68.6 | element 7 |
| 14 | 289.058 | d14 | air |  |
| 15 | 134.709 | 5.51 | 1.43875 / 94.7 | element 8 |
| 16 | -294.584 | 0.2 | air |  |
| 17 | 65.635 | 6.62 | 1.497 / 81.5 | element 9 |
| 18 | 444.827 | 29.83 | air |  |
| 19 | infinity | 0.01 | air | stop |
| 20 | 68.881 | 3.53 | 1.497 / 81.5 | element 10 |
| 21 | 167.836 | 2.46 | air |  |
| 22 | -145.136 | 2 | 1.72916 / 54.1 | element 11 |
| 23 | 44.979 | 3.63 | air |  |
| 24 | 101.451 | 1.8 | 1.83481 / 42.7 | element 12 |
| 25 | 62.708 | 5.73 | 1.497 / 81.5 | element 13 |
| 26 | -124.805 | 0.15 | air |  |
| 27 | 99.323 | 2.91 | 1.804 / 46.5 | element 14 |
| 28 | 920.217 | 3.78 | air |  |
| 29 | -77.925 | 1.8 | 1.72047 / 34.7 | element 15 |
| 30 | -291.757 | 0.14 | air |  |
| 31 | 72.543 | 7.03 | 1.497 / 81.5 | element 16 |
| 32 | -63.811 | d32 | air |  |
| 33 | 67.818 | 1.8 | 1.92286 / 20.9 | element 17 |
| 34 | 49.926 | 2.84 | air |  |
| 35 | -418.819 | 1.3 | 1.497 / 81.5 | element 18 |
| 36 | 60.744 | d36 | air |  |
| 37 | 169.755 | 2 | 1.497 / 81.5 | element 19 |
| 38 | 54.274 | 1.79 | air |  |
| 39 | 87.282 | 3.82 | 1.738 / 32.3 | element 20 |
| 40 | -2061.573 | 0.15 | air |  |
| 41 | 70.343 | 7.19 | 1.6134 / 44.3 | element 21 |
| 42 | -88.421 | 0.2 | air |  |
| 43 | -172.56 | 2 | 1.497 / 81.5 | element 22 |
| 44 | 84.236 | 4.18 | air |  |
| 45 | -98.387 | 2 | 1.59282 / 68.6 | element 23 |
| 46 | 311.306 | 46.68 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 205 | mm | 0.82 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.68 | mm | 0.187 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 6.02 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 282.75 | mm | 1.13 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.68 | mm | 0.187 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.38 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 390 | mm | 1.56 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.68 | mm | 0.195 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.18 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
