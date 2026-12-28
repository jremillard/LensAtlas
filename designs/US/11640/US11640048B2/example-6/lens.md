# Zoom lens, 13 elements, 100 to 349.99 mm, f/5.55 to 8.24

- lens: US11640048B2/example-6
- source: US11640048B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 349.99
- f_number: 5.55 to 8.24
- half_field_deg: 12.21 to 3.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus and
image pickup system having the same". It has 13 elements with spherical surfaces only. The focal
length is 100 to 349.99 mm at f/5.55 to 8.24, with a half field of 12.21 to 3.54 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 5.55 | 12.21 | 6.48 | 40.5 | 10.05 | 48.38 |
| 2 | 160 | 6.6 | 7.7 | 44.75 | 26.5 | 7.52 | 62.56 |
| 3 | 349.99 | 8.24 | 3.54 | 102.77 | 1.91 | 7.05 | 84.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.899 | 2 | 1.8919 / 37.1 | element 1 |
| 2 | 54.867 | 8.15 | 1.497 / 81.5 | element 2 |
| 3 | 268.615 | d3 | air |  |
| 4 | -82.783 | 1.18 | 1.804 / 46.5 | element 3 |
| 5 | 34.353 | 0.37 | air |  |
| 6 | 35.394 | 2.78 | 2.00069 / 25.5 | element 4 |
| 7 | 89.376 | d7 | air |  |
| 8 | 65.716 | 3.88 | 1.48749 / 70.2 | element 5 |
| 9 | -78.4 | 0.15 | air |  |
| 10 | 35.993 | 5.75 | 1.48749 / 70.2 | element 6 |
| 11 | -48.034 | 1.2 | 1.90525 / 35 | element 7 |
| 12 | 107.202 | 4.22 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 52.41 | 1.2 | 1.8515 / 40.8 | element 8 |
| 15 | 28.281 | 5.71 | 1.53172 / 48.8 | element 9 |
| 16 | -50.911 | 15.01 | air |  |
| 17 | 77.821 | 1.6 | 1.84666 / 23.8 | element 10 |
| 18 | 133.09 | 3.06 | air |  |
| 19 | -67.742 | 2.25 | 1.71736 / 29.5 | element 11 |
| 20 | -31.675 | 0.97 | air |  |
| 21 | -35.495 | 1.19 | 1.7725 / 49.6 | element 12 |
| 22 | -277.702 | 6.23 | air |  |
| 23 | -24.949 | 1.2 | 1.7725 / 49.6 | element 13 |
| 24 | -145.477 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 48.38 | mm | 0.194 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 12.21 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 160 | mm | 0.64 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 62.56 | mm | 0.25 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.7 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 349.99 | mm | 1.4 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 84.06 | mm | 0.336 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.54 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
