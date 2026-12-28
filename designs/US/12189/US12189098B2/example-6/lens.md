# Zoom lens, 12 elements, 50.36 to 150 mm, f/4.12

- lens: US12189098B2/example-6
- source: US12189098B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 50.36 to 150
- f_number: 4.12
- half_field_deg: 12.1 to 4.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
12 elements with spherical surfaces only. The focal length is 50.36 to 150 mm at f/4.12, with a half
field of 12.1 to 4.01 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 50.36 | 4.12 | 12.1 | 1.25 | 34.16 | 14 | 14.65 |
| 2 | 94.13 | 4.12 | 6.41 | 20.25 | 15.16 | 5.92 | 22.73 |
| 3 | 150 | 4.12 | 4.01 | 32.91 | 2.5 | 13.69 | 14.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 183.897 | 2.86 | 1.497 / 81.5 | element 1 |
| 2 | -164.756 | 0.2 | air |  |
| 3 | 44.535 | 4.37 | 1.497 / 81.5 | element 2 |
| 4 | 327.457 | 13.5 | air |  |
| 5 | 1448.057 | 1.2 | 1.85478 / 24.8 | element 3 |
| 6 | 95.116 | d6 | air |  |
| 7 | 109.04 | 1 | 1.497 / 81.5 | element 4 |
| 8 | 26.58 | 2.12 | air |  |
| 9 | -35.01 | 0.8 | 1.83481 / 42.7 | element 5 |
| 10 | 51.613 | 1.24 | 1.95906 / 17.5 | element 6 |
| 11 | 4281.22 | d11 | air |  |
| 12 | infinity | 1.99 | air | stop |
| 13 | 29.085 | 3.58 | 1.497 / 81.5 | element 7 |
| 14 | -32.787 | 0.19 | air |  |
| 15 | 24.189 | 4.34 | 1.48749 / 70.2 | element 8 |
| 16 | -21.298 | 0.8 | 1.90366 / 31.3 | element 9 |
| 17 | 113.532 | 10.91 | air |  |
| 18 | 51.154 | 2.43 | 1.72825 / 28.5 | element 10 |
| 19 | -29.228 | 5.52 | air |  |
| 20 | -18.46 | 0.8 | 1.7725 / 49.6 | element 11 |
| 21 | 20.506 | d21 | air |  |
| 22 | 28.397 | 3.91 | 1.497 / 81.5 | element 12 |
| 23 | -89.54 | d23 | air |  |
| 24 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.36 | mm | 0.201 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 16.44 | mm | 0.0658 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 12.1 deg, position 1 | 10.72 | mm | 0.214 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 94.13 | mm | 0.377 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 24.52 | mm | 0.0981 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.41 deg, position 2 | 10.72 | mm | 0.214 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 16.75 | mm | 0.075 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.01 deg, position 3 | 10.72 | mm | 0.214 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
