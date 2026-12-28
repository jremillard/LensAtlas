# Zoom lens, 14 elements, 100.04 to 387.8 mm, f/5.77 to 8.24

- lens: US11448862B2/embodiment-6
- source: US11448862B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100.04 to 387.8
- f_number: 5.77 to 8.24
- half_field_deg: 12.2 to 3.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and imaging apparatus including the
same". It has 14 elements with spherical surfaces only. The focal length is 100.04 to 387.8 mm at
f/5.77 to 8.24, with a half field of 12.2 to 3.19 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d9 | d14 | d20 | d23 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 100.04 | 5.77 | 12.2 | 1.5 | 17.91 | 27.39 | 25.74 | 8.32 | 24.16 | 10.02 |
| 2 | 198.04 | 7.1 | 6.23 | 45.06 | 19.3 | 16.67 | 13.16 | 20.9 | 15.38 | 28.12 |
| 3 | 387.8 | 8.24 | 3.19 | 71.5 | 2.97 | 12.79 | 0.62 | 33.44 | 1.48 | 62.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.618 | 4.72 | 1.43875 / 94.7 | element 1 |
| 2 | 1260.642 | 0.1 | air |  |
| 3 | 74.128 | 1.7 | 1.883 / 40.8 | element 2 |
| 4 | 50.653 | 6.14 | 1.43875 / 94.7 | element 3 |
| 5 | 322.719 | d5 | air |  |
| 6 | infinity | 3.48 | air |  |
| 7 | -149.961 | 1.15 | 1.72916 / 54.7 | element 4 |
| 8 | 23.539 | 2.61 | 1.85883 / 30 | element 5 |
| 9 | 51.195 | d9 | air |  |
| 10 | infinity | 0.27 | air | stop |
| 11 | 45.951 | 3.8 | 1.497 / 81.5 | element 6 |
| 12 | -41.869 | 5.61 | air |  |
| 13 | -30.486 | 0.8 | 1.755 / 52.3 | element 7 |
| 14 | -103.796 | d14 | air |  |
| 15 | 1385.106 | 0.8 | 1.98612 / 16.5 | element 8 |
| 16 | 71.115 | 0.32 | air |  |
| 17 | 103.26 | 3.74 | 1.51742 / 52.2 | element 9 |
| 18 | -37.827 | 0.15 | air |  |
| 19 | 48.317 | 2.4 | 1.6727 / 32.1 | element 10 |
| 20 | 975.142 | d20 | air |  |
| 21 | 198.064 | 1 | 1.95375 / 32.3 | element 11 |
| 22 | 23.309 | 2.35 | 1.98612 / 16.5 | element 12 |
| 23 | 36.256 | d23 | air |  |
| 24 | -139.52 | 2.24 | 1.6727 / 32.1 | element 13 |
| 25 | -55.923 | d25 | air |  |
| 26 | -47.418 | 1 | 1.497 / 81.5 | element 14 |
| 27 | 572.236 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100.04 | mm | 0.4 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 12.2 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 198.04 | mm | 0.792 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.23 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 387.8 | mm | 1.55 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.19 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 22.8752), `ih_2` (calculated 22.6156), `ih_3` (calculated
  22.2284): the printed height is that without distortion.
