# Zoom lens, 9 elements, 3.48 to 8.52 mm, f/2.27 to 3.5

- lens: US11681129B2/example-3
- source: US11681129B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.48 to 8.52
- f_number: 2.27 to 3.5
- half_field_deg: 42.98 to 20.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, lens apparatus, and image pickup
apparatus". It has 9 elements with spherical surfaces only. The focal length is 3.48 to 8.52 mm at
f/2.27 to 3.5, with a half field of 42.98 to 20.82 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d17 |
|---|---|---|---|---|---|
| 1 | 3.48 | 2.27 | 42.98 | 11.18 | 5.14 |
| 2 | 6 | 2.86 | 28.38 | 4.29 | 8.46 |
| 3 | 8.52 | 3.5 | 20.82 | 1.48 | 11.79 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.304 | 0.55 | 1.90366 / 31.3 | element 1 |
| 2 | 6.111 | 2.28 | air |  |
| 3 | -33.148 | 0.45 | 1.6968 / 55.5 | element 2 |
| 4 | 8.48 | 0.78 | air |  |
| 5 | 9.979 | 1.66 | 1.92286 / 18.9 | element 3 |
| 6 | 63.083 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 15.89 | 1.6 | 1.497 / 81.5 | element 4 |
| 9 | -45.173 | 0.1 | air |  |
| 10 | 9.109 | 1.2 | 1.497 / 81.5 | element 5 |
| 11 | 51.568 | 0.1 | air |  |
| 12 | 5.915 | 2.77 | 1.497 / 81.5 | element 6 |
| 13 | -9.222 | 0.58 | 1.59551 / 39.2 | element 7 |
| 14 | 4.334 | 1.1 | air |  |
| 15 | 8.808 | 3.13 | 1.65844 / 50.9 | element 8 |
| 16 | -4.145 | 1.08 | 1.90366 / 31.3 | element 9 |
| 17 | -10.176 | d17 | air |  |
| 18 | infinity | 0.8 | 1.52 / 61.4 |  |
| 19 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.48 | mm | 0.0139 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.36 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.98 deg, position 1 | 3.24 | mm | 0.0648 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.36 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.38 deg, position 2 | 3.24 | mm | 0.0648 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 8.52 | mm | 0.0341 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.36 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 20.82 deg, position 3 | 3.24 | mm | 0.0648 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.48648), `ih_2` (calculated 2.93442), `ih_3` (calculated
  3.08146): the printed height is that without distortion.
- **Doubtful value** `bf_2` (calculated 0.371801): printed BF 0.36 is the fixed last spacing;
  paraxial image is 0.3718.
- **Doubtful value** `bf_3` (calculated 0.36824): printed BF 0.36 is the fixed last spacing;
  paraxial image is 0.3682.
