# Zoom lens, 20 elements, 9 to 164.7 mm, f/1.87 to 2.64

- lens: US8179609B2/embodiment-8
- source: US8179609B2
- example: Numerical Embodiment 8, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 164.7
- f_number: 1.87 to 2.64
- half_field_deg: 31.43 to 1.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 20 elements with spherical surfaces only. The focal length is 9 to 164.7
mm at f/1.87 to 2.64, with a half field of 31.43 to 1.91 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d17 | d21 | d38 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9 | 1.87 | 31.43 | 1.02 | 52.53 | 6.36 | 10.22 | 6.989564 |
| 2 | 17.84 | 1.86 | 17.13 | 20.37 | 23.62 | 10.4 | 15.74 | 7.003584 |
| 3 | 164.7 | 2.64 | 1.91 | 51.39 | 5.95 | 2.44 | 10.36 | 7.024633 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 239.363 | 2.2 | 1.7552 / 27.5 | element 1 |
| 2 | 69.351 | 9.58 | 1.48749 / 70.2 | element 2 |
| 3 | -602.651 | 0.15 | air |  |
| 4 | 72.682 | 7.26 | 1.603 / 65.4 | element 3 |
| 5 | 480.378 | 0.15 | air |  |
| 6 | 67.458 | 4.92 | 1.7725 / 49.5 | element 4 |
| 7 | 143.393 | d7 | air |  |
| 8 | 152.912 | 0.75 | 2.00069 / 25.5 | element 5 |
| 9 | 14.726 | 5.69 | air |  |
| 10 | -53.114 | 4.84 | 1.92286 / 18.9 | element 6 |
| 11 | -15.744 | 0.7 | 1.883 / 40.8 | element 7 |
| 12 | 75.034 | 0.45 | air |  |
| 13 | 29.992 | 2.37 | 1.80809 / 22.8 | element 8 |
| 14 | 88.684 | d14 | air |  |
| 15 | -31.536 | 0.75 | 1.8044 / 39.6 | element 9 |
| 16 | 65.5 | 2.39 | 1.92286 / 18.9 | element 10 |
| 17 | -1479.23 | d17 | air |  |
| 18 | 372.243 | 4.34 | 1.50127 / 56.5 | element 11 |
| 19 | -35.011 | 0.15 | air |  |
| 20 | 326.759 | 2.94 | 1.51633 / 64.1 | element 12 |
| 21 | -120.463 | d21 | air |  |
| 22 | infinity | 1.5 | air | stop |
| 23 | 72.445 | 7.23 | 1.50127 / 56.5 | element 13 |
| 24 | -31.096 | 1.1 | 1.834 / 37.2 | element 14 |
| 25 | -99.101 | 35.57 | air |  |
| 26 | 97.678 | 4.97 | 1.51633 / 64.1 | element 15 |
| 27 | -53.578 | 4.86 | air |  |
| 28 | -249.97 | 1.2 | 1.834 / 37.2 | element 16 |
| 29 | 21.347 | 6.48 | 1.56732 / 42.8 | element 17 |
| 30 | -194.066 | 0.5 | air |  |
| 31 | 75.579 | 6.53 | 1.51633 / 64.1 | element 18 |
| 32 | -25.11 | 1.2 | 1.834 / 37.2 | element 19 |
| 33 | 959.411 | 0.3 | air |  |
| 34 | 49.106 | 5.58 | 1.57501 / 41.5 | element 20 |
| 35 | -42.099 | 5 | air |  |
| 36 | infinity | 30 | 1.60342 / 38 |  |
| 37 | infinity | 16.2 | 1.51633 / 64.2 |  |
| 38 | infinity | d38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.43 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 17.84 | mm | 0.0714 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.13 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 164.7 | mm | 0.659 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 7 | mm | 0.0823 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.91 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 5.23913), `ih_2` (calculated 5.76009), `ih_3` (calculated
  5.61744): the printed height is that without distortion.
