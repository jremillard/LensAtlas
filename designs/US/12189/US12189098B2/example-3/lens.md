# Zoom lens, 10 elements, 70 to 150 mm, f/4.12 to 4.84

- lens: US12189098B2/example-3
- source: US12189098B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70 to 150
- f_number: 4.12 to 4.84
- half_field_deg: 8.81 to 4.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
10 elements with spherical surfaces only. The focal length is 70 to 150 mm at f/4.12 to 4.84, with a
half field of 8.81 to 4.07 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 70 | 4.12 | 8.81 | 5.12 | 27.7 | 2.91 | 10.66 | 40.43 |
| 2 | 105.54 | 4.84 | 5.82 | 18.76 | 14.07 | 3.43 | 13.75 | 36.82 |
| 3 | 150 | 4.84 | 4.07 | 29.91 | 2.91 | 3.86 | 27.2 | 22.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.782 | 4.13 | 1.497 / 81.6 | element 1 |
| 2 | -133.782 | 0.2 | air |  |
| 3 | 35.717 | 5.68 | 1.497 / 81.6 | element 2 |
| 4 | 201.019 | 9.86 | air |  |
| 5 | 11281.738 | 1.2 | 1.7495 / 35.3 | element 3 |
| 6 | 56.45 | d6 | air |  |
| 7 | -74.976 | 0.7 | 1.95375 / 32.3 | element 4 |
| 8 | 18.809 | 1.6 | 1.94594 / 18 | element 5 |
| 9 | 51.428 | d9 | air |  |
| 10 | infinity | 0.65 | air | stop |
| 11 | 18.732 | 4.48 | 1.63854 / 55.4 | element 6 |
| 12 | -41.72 | 0.2 | air |  |
| 13 | 40.386 | 5.67 | 1.59282 / 68.6 | element 7 |
| 14 | -16.362 | 0.8 | 2.0033 / 28.3 | element 8 |
| 15 | -1420.006 | d15 | air |  |
| 16 | -31.427 | 0.7 | 1.53775 / 74.7 | element 9 |
| 17 | 15.859 | d17 | air |  |
| 18 | 45.758 | 3.47 | 1.7495 / 35.3 | element 10 |
| 19 | -104.537 | d19 | air |  |
| 20 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70 | mm | 0.28 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 42.23 | mm | 0.169 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 8.81 deg, position 1 | 10.72 | mm | 0.214 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 105.54 | mm | 0.422 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 38.61 | mm | 0.154 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.82 deg, position 2 | 10.72 | mm | 0.214 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 24.73 | mm | 0.0989 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.07 deg, position 3 | 10.72 | mm | 0.214 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
