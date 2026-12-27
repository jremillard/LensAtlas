# Zoom lens, 21 elements, 20 to 100 mm, f/4

- lens: US9116336B2/embodiment-2
- source: US9116336B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20 to 100
- f_number: 4
- half_field_deg: 36.5 to 8.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 21 elements with spherical surfaces only. The focal length is 20 to 100 mm at f/4,
with a half field of 36.5 to 8.42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d17 | d22 | d25 | d37 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20 | 4 | 36.5 | 0.7 | 59.72 | 2.95 | 4.97 | 39.895856 |
| 2 | 50 | 4 | 16.49 | 25.53 | 26.1 | 9.79 | 6.92 | 39.914502 |
| 3 | 100 | 4 | 8.42 | 39.48 | 5.93 | 16.12 | 6.8 | 39.929623 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 196.447 | 2.5 | 1.7725 / 49.6 | element 1 |
| 2 | 56.3 | 11.71 | air |  |
| 3 | -204.017 | 2.3 | 1.883 / 40.8 | element 2 |
| 4 | 397.255 | 7.15 | 1.618 / 63.3 | element 3 |
| 5 | -157.213 | 0.15 | air |  |
| 6 | 89.871 | 1.9 | 1.84666 / 23.8 | element 4 |
| 7 | 69.04 | 12.75 | 1.43875 / 94.9 | element 5 |
| 8 | -147.201 | 0.15 | air |  |
| 9 | 66.362 | 10.76 | 1.72916 / 54.7 | element 6 |
| 10 | -481.682 | d10 | air |  |
| 11 | 1219.045 | 1.5 | 1.883 / 40.8 | element 7 |
| 12 | 24.099 | 6.8 | air |  |
| 13 | -56.289 | 1.4 | 1.83481 / 42.7 | element 8 |
| 14 | 59.014 | 0.1 | air |  |
| 15 | 44.25 | 8.61 | 1.76182 / 26.5 | element 9 |
| 16 | -26.729 | 1.3 | 1.883 / 40.8 | element 10 |
| 17 | -83.819 | d17 | air |  |
| 18 | 506.992 | 5.15 | 1.497 / 81.5 | element 11 |
| 19 | -38.934 | 0.15 | air |  |
| 20 | 51.641 | 5.74 | 1.72916 / 54.7 | element 12 |
| 21 | -30.423 | 1.4 | 1.84666 / 23.8 | element 13 |
| 22 | -107.336 | d22 | air |  |
| 23 | -47.36 | 2.87 | 1.84666 / 23.8 | element 14 |
| 24 | -19.14 | 1.2 | 1.7725 / 49.6 | element 15 |
| 25 | 130.286 | d25 | air |  |
| 26 | infinity | 1 | air | stop |
| 27 | 15.31 | 2.62 | 1.59522 / 67.7 | element 16 |
| 28 | 23.659 | 3.43 | air |  |
| 29 | -707.868 | 1.96 | 1.84666 / 23.8 | element 17 |
| 30 | -76.911 | 1.5 | 1.801 / 35 | element 18 |
| 31 | 32.126 | 15 | air |  |
| 32 | 86.74 | 5.21 | 1.497 / 81.5 | element 19 |
| 33 | -24.325 | 4.57 | air |  |
| 34 | -14.665 | 1.5 | 1.72047 / 34.7 | element 20 |
| 35 | -39.841 | 2 | air |  |
| 36 | 63.838 | 5.8 | 1.43875 / 94.9 | element 21 |
| 37 | -27.569 | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20 | mm | 0.08 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.9 | mm | 0.16 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.9 | mm | 0.16 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.9 | mm | 0.16 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
