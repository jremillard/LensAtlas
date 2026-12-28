# Zoom lens, 9 elements, 68.17 to 156.8 mm, f/4.12

- lens: US12189098B2/example-5
- source: US12189098B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 68.17 to 156.8
- f_number: 4.12
- half_field_deg: 8.9 to 3.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
9 elements with spherical surfaces only. The focal length is 68.17 to 156.8 mm at f/4.12, with a
half field of 8.9 to 3.89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d6 | d8 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 68.17 | 4.12 | 8.9 | 1.38 | 7.04 | 43.09 | 20.26 | 7.23 |
| 2 | 126.83 | 4.12 | 4.79 | 36.37 | 13.55 | 1.59 | 8.08 | 19.41 |
| 3 | 156.8 | 4.12 | 3.89 | 48.03 | 2.32 | 1.15 | 2.42 | 25.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.858 | 7.63 | 1.497 / 81.5 | element 1 |
| 2 | -79.53 | 2.83 | air |  |
| 3 | -71.562 | 1.3 | 1.883 / 40.8 | element 2 |
| 4 | -274.316 | d4 | air |  |
| 5 | -77.084 | 0.8 | 1.57099 / 50.8 | element 3 |
| 6 | 53.024 | d6 | air |  |
| 7 | 107.81 | 0.81 | 1.95906 / 17.5 | element 4 |
| 8 | 193.512 | d8 | air |  |
| 9 | 24.269 | 3.53 | 1.48749 / 70.2 | element 5 |
| 10 | -141.966 | 8.43 | air |  |
| 11 | infinity | 8.12 | air | stop |
| 12 | 39.009 | 1.71 | 1.53775 / 74.7 | element 6 |
| 13 | -57.992 | 0.46 | air |  |
| 14 | -26.465 | 0.6 | 1.963 / 24.1 | element 7 |
| 15 | -98.143 | d15 | air |  |
| 16 | -34.48 | 0.59 | 1.497 / 81.5 | element 8 |
| 17 | 21.934 | d17 | air |  |
| 18 | -706.48 | 2.28 | 1.92286 / 18.9 | element 9 |
| 19 | -40.776 | 6.78 | air |  |
| 20 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 68.17 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.57 | mm | 0.0343 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 8.9 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 126.83 | mm | 0.507 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.57 | mm | 0.0634 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.79 deg, position 2 | 10.82 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 156.8 | mm | 0.627 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.57 | mm | 0.0784 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.89 deg, position 3 | 10.82 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
