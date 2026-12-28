# Zoom lens, 13 elements, 94.36 to 147.42 mm, f/4.12 to 4.64

- lens: US12189098B2/example-4
- source: US12189098B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 94.36 to 147.42
- f_number: 4.12 to 4.64
- half_field_deg: 6.46 to 4.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
13 elements with spherical surfaces only. The focal length is 94.36 to 147.42 mm at f/4.12 to 4.64,
with a half field of 6.46 to 4.06 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 94.36 | 4.12 | 6.46 | 1.6 | 16.56 | 31.5 | 17.22 |
| 2 | 118.27 | 4.63 | 5.08 | 8.78 | 9.38 | 20.15 | 28.57 |
| 3 | 147.42 | 4.64 | 4.06 | 14.65 | 3.51 | 16.03 | 32.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 173.951 | 3.29 | 1.497 / 81.6 | element 1 |
| 2 | -173.951 | 0.2 | air |  |
| 3 | 36.009 | 1.2 | 1.76182 / 26.5 | element 2 |
| 4 | 31.126 | 6.59 | 1.497 / 81.6 | element 3 |
| 5 | 164.821 | 22.99 | air |  |
| 6 | -369.147 | 1.2 | 1.69895 / 30.1 | element 4 |
| 7 | 49.265 | d7 | air |  |
| 8 | 28.138 | 0.8 | 1.5168 / 64.2 | element 5 |
| 9 | 24.125 | 1.79 | air |  |
| 10 | -33.276 | 0.7 | 1.83481 / 42.7 | element 6 |
| 11 | 21.542 | 1.39 | 1.94594 / 18 | element 7 |
| 12 | 61.963 | d12 | air |  |
| 13 | infinity | 0.68 | air | stop |
| 14 | 41.273 | 3.99 | 1.6968 / 55.5 | element 8 |
| 15 | -36.994 | 0.19 | air |  |
| 16 | 31.334 | 3.59 | 1.62041 / 60.3 | element 9 |
| 17 | -23.866 | 0.8 | 1.92286 / 18.9 | element 10 |
| 18 | 337.121 | 4 | air |  |
| 19 | 29.813 | 2.47 | 1.92286 / 18.9 | element 11 |
| 20 | -23.865 | 0.7 | 1.90366 / 31.3 | element 12 |
| 21 | 17.305 | d21 | air |  |
| 22 | -55.688 | 2.7 | 1.48749 / 70.2 | element 13 |
| 23 | -27.644 | d23 | air |  |
| 24 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 94.36 | mm | 0.377 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 19 | mm | 0.076 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 6.46 deg, position 1 | 10.72 | mm | 0.214 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 118.27 | mm | 0.473 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 30.36 | mm | 0.121 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.08 deg, position 2 | 10.72 | mm | 0.214 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 147.42 | mm | 0.59 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 34.48 | mm | 0.138 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.06 deg, position 3 | 10.72 | mm | 0.214 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
