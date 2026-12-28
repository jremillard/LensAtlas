# Zoom lens, 15 elements, 71.98 to 289.94 mm, f/4.16 to 5.88

- lens: US9509912B2/embodiment-6
- source: US9509912B2
- example: Numerical Embodiment 6, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.98 to 289.94
- f_number: 4.16 to 5.88
- half_field_deg: 10.75 to 2.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements with spherical surfaces only. The focal length is 71.98 to
289.94 mm at f/4.16 to 5.88, with a half field of 10.75 to 2.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d22 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 71.98 | 4.16 | 10.75 | 2.29 | 13.24 | 18.44 | 4.15 | 19.44 | 42.84 |
| 2 | 132.96 | 5.81 | 5.87 | 39.13 | 9.03 | -7.81 | 2.62 | 20.98 | 73.31 |
| 3 | 289.94 | 5.88 | 2.7 | 80.19 | 1.45 | 7.7 | 3.11 | 20.49 | 65.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.372 | 4.94 | 1.87394 / 33.2 | element 1 |
| 2 | 116.578 | 0.15 | air |  |
| 3 | 81.662 | 1.7 | 1.86471 / 31.2 | element 2 |
| 4 | 35.777 | 8.02 | 1.497 / 81.5 | element 3 |
| 5 | 151.352 | d5 | air |  |
| 6 | -62.903 | 0.9 | 1.84659 / 38.2 | element 4 |
| 7 | 22.19 | 2.88 | 1.92286 / 18.9 | element 5 |
| 8 | 96.712 | 1.86 | air |  |
| 9 | -33.489 | 0.8 | 1.83258 / 42.2 | element 6 |
| 10 | infinity | d10 | air |  |
| 11 | 333.03 | 3.85 | 1.804 / 46.6 | element 7 |
| 12 | -34.574 | -0.02 | air |  |
| 13 | 46.736 | 5.65 | 1.497 / 81.5 | element 8 |
| 14 | -33.218 | 1.1 | 1.90366 / 31.3 | element 9 |
| 15 | -358.332 | 2.11 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 101.897 | 2 | 1.8061 / 33.3 | element 10 |
| 18 | 32.992 | 0.74 | air |  |
| 19 | 56.958 | 3.28 | 1.72916 / 54.7 | element 11 |
| 20 | -90.295 | 0.1 | air |  |
| 21 | 23.551 | 4.55 | 1.48429 / 78.7 | element 12 |
| 22 | -754.746 | d22 | air |  |
| 23 | -160.298 | 1.67 | 1.50885 / 53 | element 13 |
| 24 | -43.608 | 3.51 | air |  |
| 25 | -46.619 | 0.7 | 1.73567 / 57.4 | element 14 |
| 26 | 23.843 | d26 | air |  |
| 27 | -36.498 | 2.86 | 1.76161 / 27.2 | element 15 |
| 28 | -26.197 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.98 | mm | 0.288 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.84 | mm | 0.171 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 10.75 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 132.96 | mm | 0.532 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 73.31 | mm | 0.293 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.87 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 289.94 | mm | 1.16 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.38 | mm | 0.262 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.7 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
