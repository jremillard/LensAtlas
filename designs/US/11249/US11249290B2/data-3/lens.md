# Zoom lens, 12 elements, 13.93 to 69 mm, f/5.6 to 6.6

- lens: US11249290B2/data-3
- source: US11249290B2
- example: Numerical Data 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 13.93 to 69
- f_number: 5.6 to 6.6
- half_field_deg: 12.15 to 2.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements with spherical surfaces only. The focal length is 13.93 to
69 mm at f/5.6 to 6.6, with a half field of 12.15 to 2.49 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 13.93 | 5.6 | 12.15 | 1.12 | 13.65 | 9.5 | 1.81 |
| 2 | 69 | 6.6 | 2.49 | 14.02 | 0.75 | 3 | 8.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.696 | 1.48 | 1.60311 / 60.6 | element 1 |
| 2 | -582.068 | 0.15 | air |  |
| 3 | 12.233 | 0.45 | 1.85478 / 24.8 | element 2 |
| 4 | 9.27 | 1.71 | 1.497 / 81.5 | element 3 |
| 5 | 19.153 | d5 | air |  |
| 6 | 343.667 | 0.4 | 1.83481 / 42.7 | element 4 |
| 7 | 20.802 | 0.62 | air |  |
| 8 | -17.856 | 0.4 | 1.83481 / 42.7 | element 5 |
| 9 | 9.575 | 1.09 | 1.95906 / 17.5 | element 6 |
| 10 | 29.084 | d10 | air |  |
| 11 | infinity | 0.2 | air | stop |
| 12 | 28.013 | 2.2 | 1.48749 / 70.2 | element 7 |
| 13 | -4.516 | 0.4 | 1.91082 / 35.3 | element 8 |
| 14 | -8.505 | 1.38 | air |  |
| 15 | 40.584 | 1.36 | 1.48749 / 70.2 | element 9 |
| 16 | -9.242 | d16 | air |  |
| 17 | -12.013 | 1.01 | 1.72825 / 28.5 | element 10 |
| 18 | -6.23 | 1.28 | air |  |
| 19 | -4.709 | 0.4 | 1.7725 / 49.6 | element 11 |
| 20 | 44.234 | d20 | air |  |
| 21 | -101.818 | 1.09 | 1.48749 / 70.2 | element 12 |
| 22 | -11.566 | 1 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 24 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.93 | mm | 0.0557 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.03 | mm | 0.0121 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 12.15 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 69 | mm | 0.276 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.03 | mm | 0.0345 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 2.49 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
