# Zoom lens, 21 elements, 8 to 165.22 mm, f/1.9 to 2.73

- lens: US8179609B2/embodiment-3
- source: US8179609B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 165.22
- f_number: 1.9 to 2.73
- half_field_deg: 34.51 to 1.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 21 elements with spherical surfaces only. The focal length is 8 to
165.22 mm at f/1.9 to 2.73, with a half field of 34.51 to 1.91 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d17 | d20 | d22 | d41 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8 | 1.9 | 34.51 | 0.09 | 56.33 | 5.34 | 3.81 | 8.243276 |
| 2 | 10.51 | 1.9 | 27.62 | 7.54 | 38.02 | 8.48 | 11.53 | 8.23474 |
| 3 | 165.22 | 2.73 | 1.91 | 51.77 | 7.62 | 1.26 | 4.91 | 8.2481 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -194.969 | 2.3 | 1.7552 / 27.5 | element 1 |
| 2 | 151.569 | 5.79 | air |  |
| 3 | 526.478 | 7.89 | 1.43875 / 95 | element 2 |
| 4 | -155.307 | 0.4 | air |  |
| 5 | 183.311 | 8.31 | 1.43387 / 95.1 | element 3 |
| 6 | -217.52 | 6.54 | air |  |
| 7 | 121.218 | 9.13 | 1.5924 / 68.3 | element 4 |
| 8 | -285.619 | 0.15 | air |  |
| 9 | 57.054 | 5.51 | 1.755 / 52.3 | element 5 |
| 10 | 103.207 | d10 | air |  |
| 11 | 61.128 | 1 | 1.883 / 40.8 | element 6 |
| 12 | 13.805 | 6.23 | air |  |
| 13 | -46.148 | 7.2 | 1.80809 / 22.8 | element 7 |
| 14 | -12.311 | 0.75 | 1.883 / 40.8 | element 8 |
| 15 | 91.239 | 0.18 | air |  |
| 16 | 28.434 | 2.36 | 1.6668 / 33 | element 9 |
| 17 | 69.828 | d17 | air |  |
| 18 | -36.701 | 0.75 | 1.7432 / 49.3 | element 10 |
| 19 | 61.864 | 2.5 | 1.84649 / 23.9 | element 11 |
| 20 | -13098.195 | d20 | air |  |
| 21 | 161.505 | 4.17 | 1.71999 / 50.2 | element 12 |
| 22 | -41.459 | d22 | air |  |
| 23 | infinity | 1.5 | air | stop |
| 24 | 68.204 | 2.93 | 1.53172 / 48.8 | element 13 |
| 25 | 6294.21 | 0.15 | air |  |
| 26 | 68.581 | 6.18 | 1.48749 / 70.2 | element 14 |
| 27 | -32.653 | 1 | 1.883 / 40.8 | element 15 |
| 28 | -2158.784 | 36 | air |  |
| 29 | 301.023 | 4.32 | 1.48749 / 70.2 | element 16 |
| 30 | -39.066 | 1.17 | air |  |
| 31 | -109.789 | 1 | 1.83489 / 42.6 | element 17 |
| 32 | 21.791 | 6.98 | 1.48749 / 70.2 | element 18 |
| 33 | -94.905 | 0.15 | air |  |
| 34 | 61.773 | 7.17 | 1.497 / 81.5 | element 19 |
| 35 | -25.764 | 1 | 1.883 / 40.8 | element 20 |
| 36 | -121.376 | 0.27 | air |  |
| 37 | 57.366 | 6.14 | 1.57501 / 41.5 | element 21 |
| 38 | -38.473 | 4.5 | air |  |
| 39 | infinity | 33 | 1.60859 / 46.4 |  |
| 40 | infinity | 13.2 | 1.51633 / 64.1 |  |
| 41 | infinity | d41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.25 | mm | 0.033 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.51 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 10.51 | mm | 0.042 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 8.25 | mm | 0.033 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 27.62 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 165.22 | mm | 0.661 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 8.25 | mm | 0.0826 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.91 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 5.07809), `ih_3` (calculated 5.62522): the printed height
  is that without distortion.
