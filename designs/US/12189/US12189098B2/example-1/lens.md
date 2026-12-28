# Zoom lens, 12 elements, 49.29 to 147.49 mm, f/4.12

- lens: US12189098B2/example-1
- source: US12189098B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 49.29 to 147.49
- f_number: 4.12
- half_field_deg: 12.4 to 4.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
12 elements with spherical surfaces only. The focal length is 49.29 to 147.49 mm at f/4.12, with a
half field of 12.4 to 4.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 49.29 | 4.12 | 12.4 | 1.99 | 34.58 | 16.1 | 25.2 |
| 2 | 88.26 | 4.12 | 6.82 | 19.31 | 17.26 | 10.27 | 31.03 |
| 3 | 147.49 | 4.12 | 4.05 | 33.49 | 3.08 | 24.03 | 17.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.242 | 4 | 1.497 / 81.6 | element 1 |
| 2 | -143.242 | 0.2 | air |  |
| 3 | 43.357 | 4.5 | 1.497 / 81.6 | element 2 |
| 4 | 202.735 | 10.42 | air |  |
| 5 | 572.578 | 1.2 | 1.76182 / 26.5 | element 3 |
| 6 | 79.39 | d6 | air |  |
| 7 | 62.416 | 0.8 | 1.5168 / 64.2 | element 4 |
| 8 | 26.127 | 2.25 | air |  |
| 9 | -37.802 | 0.7 | 1.83481 / 42.7 | element 5 |
| 10 | 37.23 | 1.5 | 1.94594 / 18 | element 6 |
| 11 | 224.375 | d11 | air |  |
| 12 | infinity | 0.75 | air | stop |
| 13 | 43.472 | 3.3 | 1.6968 / 55.5 | element 7 |
| 14 | -58.067 | 0.2 | air |  |
| 15 | 21.339 | 5.8 | 1.62041 / 60.3 | element 8 |
| 16 | -43.365 | 0.8 | 1.92286 / 18.9 | element 9 |
| 17 | 47.508 | 3.75 | air |  |
| 18 | 30.401 | 4.7 | 1.92286 / 18.9 | element 10 |
| 19 | -22.57 | 0.7 | 1.90366 / 31.3 | element 11 |
| 20 | 14.836 | d20 | air |  |
| 21 | 33.444 | 2.7 | 1.48749 / 70.2 | element 12 |
| 22 | infinity | d22 | air |  |
| 23 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 49.29 | mm | 0.197 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from surface 22, plane plates counted as thickness / index | position 1 | 26.99 | mm | 0.108 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 12.4 deg, position 1 | 10.72 | mm | 0.214 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 88.26 | mm | 0.353 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from surface 22, plane plates counted as thickness / index | position 2 | 32.82 | mm | 0.131 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.82 deg, position 2 | 10.72 | mm | 0.214 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 147.49 | mm | 0.59 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from surface 22, plane plates counted as thickness / index | position 3 | 19.06 | mm | 0.0762 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.05 deg, position 3 | 10.72 | mm | 0.214 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, surface
  of the back focus.
