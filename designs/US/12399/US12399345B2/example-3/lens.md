# Zoom lens, 23 elements, 103 to 293 mm, f/2.91

- lens: US12399345B2/example-3
- source: US12399345B2
- example: Numerical Example 3, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 293
- f_number: 2.91
- half_field_deg: 11.86 to 4.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, extender, and image pickup
apparatus". It has 23 elements with spherical surfaces only. The focal length is 103 to 293 mm at
f/2.91, with a half field of 11.86 to 4.22 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d32 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 103 | 2.91 | 11.86 | 2 | 95.2 | 8.15 | 3 | 82.56 |
| 2 | 192.05 | 2.92 | 6.43 | 59.04 | 36.92 | 9.39 | 6.63 | 78.93 |
| 3 | 293 | 2.91 | 4.22 | 94 | 1.2 | 10.15 | 3 | 82.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 337.251 | 3.5 | 1.72047 / 34.7 | element 1 |
| 2 | 158.275 | 13.75 | 1.497 / 81.5 | element 2 |
| 3 | -1027.574 | 0.3 | air |  |
| 4 | 163.884 | 11.3 | 1.43875 / 94.7 | element 3 |
| 5 | 7458.212 | d5 | air |  |
| 6 | 323.613 | 5.43 | 1.6727 / 32.1 | element 4 |
| 7 | -255.837 | 6.16 | air |  |
| 8 | -195.213 | 1.8 | 1.51742 / 52.4 | element 5 |
| 9 | 57.043 | 7.51 | air |  |
| 10 | -472.171 | 1.8 | 1.497 / 81.5 | element 6 |
| 11 | 60.524 | 6.58 | 1.883 / 40.8 | element 7 |
| 12 | 228.247 | 5.21 | air |  |
| 13 | -97.594 | 1.8 | 1.755 / 52.3 | element 8 |
| 14 | -557.632 | d14 | air |  |
| 15 | 150.469 | 5.98 | 1.497 / 81.5 | element 9 |
| 16 | -278.413 | 0.3 | air |  |
| 17 | 93.334 | 5.65 | 1.497 / 81.5 | element 10 |
| 18 | 843.516 | 0.3 | air |  |
| 19 | 63.911 | 5.81 | 1.497 / 81.5 | element 11 |
| 20 | 132.786 | 9.28 | air |  |
| 21 | -168.942 | 2.2 | 1.53172 / 48.8 | element 12 |
| 22 | 52.656 | d22 | air |  |
| 23 | infinity | 0.95 | air | stop |
| 24 | 58.788 | 9.1 | 1.59522 / 67.7 | element 13 |
| 25 | -154.429 | 0.86 | air |  |
| 26 | 278.909 | 2 | 1.738 / 32.3 | element 14 |
| 27 | 48.964 | 5.05 | air |  |
| 28 | 162.568 | 1.8 | 1.72047 / 34.7 | element 15 |
| 29 | 76.835 | 5.38 | 1.59282 / 68.6 | element 16 |
| 30 | -457.24 | 0.15 | air |  |
| 31 | 64.282 | 4.7 | 1.883 / 40.8 | element 17 |
| 32 | 348.254 | d32 | air |  |
| 33 | -448.66 | 3.65 | 2.00069 / 25.5 | element 18 |
| 34 | -82.017 | 1.5 | 1.76385 / 48.5 | element 19 |
| 35 | 59.367 | d35 | air |  |
| 36 | 61.553 | 7.13 | 1.497 / 81.5 | element 20 |
| 37 | 834.029 | 0.3 | air |  |
| 38 | 64.536 | 2 | 1.7725 / 49.6 | element 21 |
| 39 | 38.148 | 0.7 | air |  |
| 40 | 39.655 | 11.97 | 1.60342 / 38 | element 22 |
| 41 | -175.599 | 0.2 | air |  |
| 42 | -198.622 | 2 | 1.71736 / 29.5 | element 23 |
| 43 | 63.81 | 25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 25 | mm | 0.1 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.86 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 192.05 | mm | 0.768 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25 | mm | 0.1 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.43 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 293 | mm | 1.17 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 25 | mm | 0.146 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.22 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
