# Zoom lens, 20 elements, 8 to 135.98 mm, f/1.8 to 2.2

- lens: US8179609B2/embodiment-2
- source: US8179609B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 135.98
- f_number: 1.8 to 2.2
- half_field_deg: 34.51 to 2.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 20 elements with spherical surfaces only. The focal length is 8 to
135.98 mm at f/1.8 to 2.2, with a half field of 34.51 to 2.32 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d17 | d20 | d24 | d39 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8 | 1.8 | 34.51 | 0.5 | 52.27 | 2.12 | 1.97 | 7.619525 |
| 2 | 16.45 | 1.8 | 18.49 | 19.05 | 22.17 | 7.71 | 7.93 | 7.630076 |
| 3 | 135.98 | 2.2 | 2.32 | 46.44 | 6.52 | 1.72 | 2.18 | 7.617114 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -227.435 | 2.2 | 1.7847 / 26.3 | element 1 |
| 2 | 138.218 | 6.29 | air |  |
| 3 | 148.718 | 12.89 | 1.43387 / 95.1 | element 2 |
| 4 | -103.869 | 6.68 | air |  |
| 5 | 184.34 | 5.02 | 1.43387 / 95.1 | element 3 |
| 6 | -1372.972 | 0.45 | air |  |
| 7 | 104.339 | 6.86 | 1.5924 / 68.3 | element 4 |
| 8 | 3343.803 | 0.15 | air |  |
| 9 | 56.116 | 6.26 | 1.7725 / 49.6 | element 5 |
| 10 | 112.801 | d10 | air |  |
| 11 | 72.784 | 0.9 | 1.883 / 40.8 | element 6 |
| 12 | 13.639 | 5.39 | air |  |
| 13 | -33.777 | 6.08 | 1.80809 / 22.8 | element 7 |
| 14 | -10.873 | 0.7 | 1.883 / 40.8 | element 8 |
| 15 | 117.634 | 0.2 | air |  |
| 16 | 31.031 | 2.19 | 1.6668 / 33 | element 9 |
| 17 | 91.395 | d17 | air |  |
| 18 | -32.813 | 0.7 | 1.757 / 47.8 | element 10 |
| 19 | 64.159 | 2.38 | 1.84649 / 23.9 | element 11 |
| 20 | -683.326 | d20 | air |  |
| 21 | -145.606 | 3.26 | 1.63854 / 55.4 | element 12 |
| 22 | -35.516 | 0.15 | air |  |
| 23 | 102.061 | 3.39 | 1.51633 / 64.1 | element 13 |
| 24 | -91.407 | d24 | air |  |
| 25 | infinity | 1.8 | air | stop |
| 26 | 44.586 | 5.88 | 1.51742 / 52.4 | element 14 |
| 27 | -42.605 | 0.9 | 1.83481 / 42.7 | element 15 |
| 28 | -308.506 | 32.4 | air |  |
| 29 | -1696.626 | 0.8 | 1.801 / 35 | element 16 |
| 30 | 20.859 | 6.74 | 1.51823 / 58.9 | element 17 |
| 31 | -58.596 | 0.15 | air |  |
| 32 | 101.955 | 6.46 | 1.497 / 81.5 | element 18 |
| 33 | -19.978 | 0.9 | 1.883 / 40.8 | element 19 |
| 34 | -64.751 | 0.2 | air |  |
| 35 | 94.895 | 5.07 | 1.54814 / 45.8 | element 20 |
| 36 | -28.534 | 4 | air |  |
| 37 | infinity | 33 | 1.60859 / 46.4 |  |
| 38 | infinity | 13.2 | 1.51633 / 64.1 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.61 | mm | 0.0304 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.51 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 16.45 | mm | 0.0658 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 7.61 | mm | 0.0304 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.49 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 135.98 | mm | 0.544 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 7.61 | mm | 0.068 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.32 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 5.11473), `ih_2` (calculated 5.95011), `ih_3` (calculated
  5.7078): the printed height is that without distortion.
