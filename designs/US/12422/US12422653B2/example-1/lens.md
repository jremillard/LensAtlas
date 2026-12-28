# Zoom lens, 16 elements, 28.8 to 79.99 mm, f/5.6 to 5.59

- lens: US12422653B2/example-1
- source: US12422653B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 79.99
- f_number: 5.6 to 5.59
- half_field_deg: 16.9 to 6.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and image pickup apparatus".
It has 16 elements with spherical surfaces only. The focal length is 28.8 to 79.99 mm at f/5.6 to
5.59, with a half field of 16.9 to 6.24 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 |
|---|---|---|---|---|---|
| 1 | 28.8 | 5.6 | 16.9 | 1 | 19.68 |
| 2 | 41.71 | 5.6 | 11.85 | 19.07 | 14.97 |
| 3 | 79.99 | 5.59 | 6.24 | 38.36 | 1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.533 | 1 | 1.85478 / 24.8 | element 1 |
| 2 | 41.3 | 0.3 | air |  |
| 3 | 43.262 | 2.96 | 1.6968 / 55.5 | element 2 |
| 4 | 91.486 | 0.1 | air |  |
| 5 | 66.448 | 3.23 | 1.59522 / 67.7 | element 3 |
| 6 | -18590.409 | d6 | air |  |
| 7 | 17.356 | 1 | 1.804 / 46.5 | element 4 |
| 8 | 14.61 | 2.32 | air |  |
| 9 | 708.342 | 1 | 1.804 / 46.5 | element 5 |
| 10 | 13.667 | 1.96 | 1.8081 / 22.8 | element 6 |
| 11 | 33.241 | 3.45 | air |  |
| 12 | -20.964 | 0.84 | 1.883 / 40.8 | element 7 |
| 13 | -32.689 | 0 | air |  |
| 14 | 67.508 | 1.13 | 1.90525 / 35 | element 8 |
| 15 | 108.263 | d15 | air |  |
| 16 | infinity | 1.32 | air | stop |
| 17 | infinity | 10 | 1.51633 / 64.1 |  |
| 18 | infinity | 10 | 1.51633 / 64.1 |  |
| 19 | infinity | 1 | air |  |
| 20 | infinity | 10 | 1.51633 / 64.1 |  |
| 21 | infinity | 10 | 1.51633 / 64.1 |  |
| 22 | infinity | 1 | air |  |
| 23 | 32.482 | 2.44 | 1.53775 / 74.7 | element 9 |
| 24 | -33.96 | 0.1 | air |  |
| 25 | 16.125 | 3.15 | 1.43875 / 94.9 | element 10 |
| 26 | -40.802 | 1.03 | 1.85478 / 24.8 | element 11 |
| 27 | 97.774 | 5.37 | air |  |
| 28 | 26.279 | 2.95 | 1.72047 / 34.7 | element 12 |
| 29 | -14.43 | 0.82 | 1.6968 / 55.5 | element 13 |
| 30 | 11.44 | 2.59 | air |  |
| 31 | -14.957 | 0.78 | 1.883 / 40.8 | element 14 |
| 32 | -19.637 | 1.4 | air |  |
| 33 | 53.143 | 0.78 | 1.9165 / 31.6 | element 15 |
| 34 | 17.979 | 2.05 | 1.68893 / 31.1 | element 16 |
| 35 | -79.431 | 33.27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 33.27 | mm | 0.133 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.9 deg, position 1 | 8.75 | mm | 0.175 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 41.71 | mm | 0.167 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.27 | mm | 0.133 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.85 deg, position 2 | 8.75 | mm | 0.175 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 79.99 | mm | 0.32 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 33.27 | mm | 0.133 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.24 deg, position 3 | 8.75 | mm | 0.175 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 8.50393), `ih_3` (calculated 8.94926): the printed height
  is that without distortion.
