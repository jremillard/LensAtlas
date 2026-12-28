# Zoom lens, 15 elements, 71.92 to 292.27 mm, f/4 to 5.83

- lens: US10585268B2/data-4
- source: US10585268B2
- example: Numerical Data 4, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.92 to 292.27
- f_number: 4 to 5.83
- half_field_deg: 16.74 to 4.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
15 elements with spherical surfaces only. The focal length is 71.92 to 292.27 mm at f/4 to 5.83,
with a half field of 16.74 to 4.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d20 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 71.92 | 4 | 16.74 | 8.25 | 35.11 | 15.61 | 9.55 | 40.15 | 8.32 |
| 2 | 131.6 | 4.79 | 9.34 | 45.22 | 24.12 | 12.05 | 7.89 | 8.16 | 56.52 |
| 3 | 292.27 | 5.83 | 4.23 | 78.57 | 1.74 | 18.77 | 2.12 | 16.21 | 69.89 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.673 | 2.1 | 1.9165 / 31.6 | element 1 |
| 2 | 54.604 | 8 | 1.497 / 81.5 | element 2 |
| 3 | -950.683 | d3 | air |  |
| 4 | -120.693 | 1.6 | 1.816 / 46.6 | element 3 |
| 5 | 134.231 | 2.02 | air |  |
| 6 | -72.556 | 1.6 | 1.883 / 40.8 | element 4 |
| 7 | 44.763 | 4.2 | 1.84666 / 23.8 | element 5 |
| 8 | -184.596 | d8 | air |  |
| 9 | infinity | 0.98 | air | stop |
| 10 | 120.5 | 3 | 1.883 / 40.8 | element 6 |
| 11 | -112.138 | 0.15 | air |  |
| 12 | 45.495 | 5.5 | 1.497 / 81.5 | element 7 |
| 13 | -72.512 | 1.25 | 2.001 / 29.1 | element 8 |
| 14 | 404.349 | d14 | air |  |
| 15 | 57.791 | 1.3 | 2.001 / 29.1 | element 9 |
| 16 | 30.842 | 3 | air |  |
| 17 | 162.567 | 2.7 | 1.7725 / 49.6 | element 10 |
| 18 | -287.655 | 0.15 | air |  |
| 19 | 32.412 | 5.5 | 1.48749 / 70.2 | element 11 |
| 20 | -67.048 | d20 | air |  |
| 21 | -107.987 | 3 | 1.72047 / 34.7 | element 12 |
| 22 | -34.786 | 1.15 | 1.53775 / 74.7 | element 13 |
| 23 | 29.728 | d23 | air |  |
| 24 | 400.072 | 3 | 1.7725 / 49.6 | element 14 |
| 25 | -700.306 | 1.5 | air |  |
| 26 | -159.978 | 2 | 1.43875 / 94.9 | element 15 |
| 27 | 160.041 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.92 | mm | 0.288 | printed | TABLE-US-00012 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.32 | mm | 0.036 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.74 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 131.6 | mm | 0.526 | printed | TABLE-US-00012 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.52 | mm | 0.226 | printed | TABLE-US-00012 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.34 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 292.27 | mm | 1.17 | printed | TABLE-US-00012 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.89 | mm | 0.28 | printed | TABLE-US-00012 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.23 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 21.067), `ih_3` (calculated 22.3746): the printed height is
  that without distortion.
