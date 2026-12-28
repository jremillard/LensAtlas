# Zoom lens, 21 elements, 103 to 490 mm, f/4.6 to 7.2

- lens: US11243385B2/example-4
- source: US11243385B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 490
- f_number: 4.6 to 7.2
- half_field_deg: 11.86 to 2.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 21 elements with spherical surfaces only. The focal length is 103 to 490 mm at
f/4.6 to 7.2, with a half field of 11.86 to 2.53 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 | d25 | d28 | d30 | d35 | d37 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.6 | 11.86 | 7.2 | 29.58 | 16.91 | 15.72 | 15.04 | 12.92 | 17.1 | 8 | 15 |
| 2 | 225 | 5.19 | 5.49 | 67.9 | 21.54 | 24.64 | 7.99 | 8.88 | 19.08 | 11.9 | 9.57 | 26.67 |
| 3 | 490 | 7.2 | 2.53 | 97.2 | 1.47 | 29.58 | 3.05 | 2.3 | 25.66 | 2.5 | 8.18 | 57.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.303 | 7.2 | 1.497 / 81.54 | element 1 |
| 2 | 1349.97 | 0.2 | air |  |
| 3 | 143.597 | 2.7 | 1.6134 / 44.27 | element 2 |
| 4 | 67.44 | 10.2 | 1.43875 / 94.66 | element 3 |
| 5 | 869.861 | d5 | air |  |
| 6 | 556.896 | 1.5 | 1.6968 / 55.53 | element 4 |
| 7 | 62.809 | 4.6 | air |  |
| 8 | -60.154 | 1.5 | 1.497 / 81.54 | element 5 |
| 9 | 75.026 | 3.7 | 1.76182 / 26.52 | element 6 |
| 10 | 458.373 | d10 | air |  |
| 11 | 53.374 | 7 | 1.497 / 81.54 | element 7 |
| 12 | -98.961 | 0.2 | air |  |
| 13 | 51.693 | 6.8 | 1.5927 / 35.31 | element 8 |
| 14 | -86.48 | 1.8 | 1.95375 / 32.32 | element 9 |
| 15 | 82.971 | 5 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -38.202 | 1.1 | 1.497 / 81.54 | element 10 |
| 18 | -265.191 | d18 | air |  |
| 19 | -442.988 | 3.9 | 1.68893 / 31.07 | element 11 |
| 20 | -39.189 | 0.2 | air |  |
| 21 | 100.464 | 4.92 | 1.51823 / 58.9 | element 12 |
| 22 | -35.777 | 1.3 | 2.0509 / 26.94 | element 13 |
| 23 | -270.993 | 0.2 | air |  |
| 24 | 43.733 | 3.55 | 1.497 / 81.54 | element 14 |
| 25 | infinity | d25 | air |  |
| 26 | 151.038 | 2.8 | 1.64769 / 33.79 | element 15 |
| 27 | -75.263 | 1.2 | 1.7725 / 49.6 | element 16 |
| 28 | 40.103 | d28 | air |  |
| 29 | 55.823 | 5.7 | 1.48749 / 70.23 | element 17 |
| 30 | -80.392 | d30 | air |  |
| 31 | -181.512 | 1.4 | 1.59282 / 68.63 | element 18 |
| 32 | 51.923 | 4 | air |  |
| 33 | -110.252 | 1.4 | 1.497 / 81.54 | element 19 |
| 34 | 57.588 | 5.08 | 1.72047 / 34.71 | element 20 |
| 35 | -202.772 | d35 | air |  |
| 36 | -52.955 | 1.8 | 1.53775 / 74.7 | element 21 |
| 37 | -160.679 | d37 | air |  |
| 38 | infinity | 1 | 1.51633 / 64.14 |  |
| 39 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 16.66 | mm | 0.0666 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.86 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 225 | mm | 0.9 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 28.33 | mm | 0.113 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.49 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 490 | mm | 1.96 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 59.19 | mm | 0.245 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.53 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
