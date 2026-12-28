# Zoom lens, 20 elements, 8 to 135.98 mm, f/1.8 to 2.16

- lens: US8179609B2/embodiment-11
- source: US8179609B2
- example: Numerical Embodiment 11, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 135.98
- f_number: 1.8 to 2.16
- half_field_deg: 34.51 to 2.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 20 elements with spherical surfaces only. The focal length is 8 to
135.98 mm at f/1.8 to 2.16, with a half field of 34.51 to 2.32 degrees. The table gives 3 positions.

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
| 1 | 8 | 1.8 | 34.51 | 0.63 | 52.83 | 3.03 | 8.87 | 7.588656 |
| 2 | 18.57 | 1.8 | 16.5 | 21.21 | 19.67 | 9.21 | 15.28 | 7.581509 |
| 3 | 135.98 | 2.16 | 2.32 | 45.11 | 8.78 | 1.81 | 9.65 | 7.612963 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -229.715 | 2.2 | 1.7847 / 26.3 | element 1 |
| 2 | 143.018 | 5.84 | air |  |
| 3 | 336.057 | 8.24 | 1.43387 / 95.1 | element 2 |
| 4 | -162.654 | 0.4 | air |  |
| 5 | 178.667 | 7.47 | 1.43387 / 95.1 | element 3 |
| 6 | -243.453 | 0.58 | air |  |
| 7 | 103.048 | 9.34 | 1.5924 / 68.3 | element 4 |
| 8 | -339.325 | 0.15 | air |  |
| 9 | 52.817 | 6.18 | 1.7725 / 49.6 | element 5 |
| 10 | 93.78 | d10 | air |  |
| 11 | 57.472 | 0.9 | 1.883 / 40.8 | element 6 |
| 12 | 13.431 | 6.43 | air |  |
| 13 | -38.436 | 6.18 | 1.80809 / 22.8 | element 7 |
| 14 | -11.763 | 0.7 | 1.883 / 40.8 | element 8 |
| 15 | 91.12 | 0.2 | air |  |
| 16 | 29.05 | 2.13 | 1.6668 / 33 | element 9 |
| 17 | 65.469 | d17 | air |  |
| 18 | -34.154 | 0.7 | 1.757 / 47.8 | element 10 |
| 19 | 60.542 | 2.31 | 1.84649 / 23.9 | element 11 |
| 20 | -2958.315 | d20 | air |  |
| 21 | -170.12 | 3.2 | 1.63854 / 55.4 | element 12 |
| 22 | -37.553 | 0.15 | air |  |
| 23 | 83.755 | 3.42 | 1.51633 / 64.1 | element 13 |
| 24 | -105.15 | d24 | air |  |
| 25 | infinity | 1.8 | air | stop |
| 26 | 47.805 | 6.42 | 1.51742 / 52.4 | element 14 |
| 27 | -42.424 | 0.9 | 1.83481 / 42.7 | element 15 |
| 28 | -344.048 | 32.4 | air |  |
| 29 | 295.423 | 0.8 | 1.801 / 35 | element 16 |
| 30 | 21.068 | 6.87 | 1.51823 / 58.9 | element 17 |
| 31 | -59.875 | 0.15 | air |  |
| 32 | 113.087 | 6.24 | 1.497 / 81.5 | element 18 |
| 33 | -21.414 | 0.9 | 1.883 / 40.8 | element 19 |
| 34 | -82.994 | 0.86 | air |  |
| 35 | 84.592 | 5 | 1.54814 / 45.8 | element 20 |
| 36 | -29.969 | 4 | air |  |
| 37 | infinity | 33 | 1.60859 / 46.4 |  |
| 38 | infinity | 13.2 | 1.51633 / 64.1 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.57 | mm | 0.0303 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.51 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 18.57 | mm | 0.0743 | printed | TABLE-US-00012 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 7.57 | mm | 0.0303 | printed | TABLE-US-00012 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.5 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 135.98 | mm | 0.544 | printed | TABLE-US-00012 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 7.57 | mm | 0.068 | printed | TABLE-US-00012 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.32 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 5.22816), `ih_2` (calculated 5.96857), `ih_3` (calculated
  5.71818): the printed height is that without distortion.
