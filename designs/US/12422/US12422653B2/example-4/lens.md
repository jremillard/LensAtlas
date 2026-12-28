# Zoom lens, 17 elements, 28.8 to 80 mm, f/3.97 to 4

- lens: US12422653B2/example-4
- source: US12422653B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 80
- f_number: 3.97 to 4
- half_field_deg: 16.9 to 6.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and image pickup apparatus".
It has 17 elements with spherical surfaces only. The focal length is 28.8 to 80 mm at f/3.97 to 4,
with a half field of 16.9 to 6.24 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d17 | d20 | d25 | d30 | d33 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.97 | 16.9 | 0.2 | 18.94 | 2.12 | 7.59 | 1.09 | 1.47 | 26.18 |
| 2 | 41.37 | 3.94 | 11.94 | 6.54 | 12.7 | 2.02 | 7.34 | 2.14 | 1.39 | 25.45 |
| 3 | 80 | 4 | 6.24 | 14.11 | 1.27 | 5.87 | 6.24 | 1.28 | 1.39 | 27.41 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air |  |
| 2 | 50.402 | 1.92 | 1.8081 / 22.8 | element 1 |
| 3 | 35.017 | 4.14 | air |  |
| 4 | 61.018 | 3.6 | 1.59522 / 67.7 | element 2 |
| 5 | -198.013 | 0.1 | air |  |
| 6 | 27.196 | 5.68 | 1.43875 / 94.7 | element 3 |
| 7 | -272.077 | d7 | air |  |
| 8 | -355.44 | 1 | 1.85026 / 32.3 | element 4 |
| 9 | 15.895 | 3.19 | air |  |
| 10 | -22.643 | 1 | 1.51633 / 64.1 | element 5 |
| 11 | 20.214 | 2.59 | 1.8081 / 22.8 | element 6 |
| 12 | -80.071 | 0.76 | air |  |
| 13 | -29.267 | 0.84 | 1.72916 / 54.7 | element 7 |
| 14 | -57.323 | d14 | air |  |
| 15 | 60.994 | 3.23 | 1.734 / 51.5 | element 8 |
| 16 | -15.526 | 0.97 | 1.8919 / 37.1 | element 9 |
| 17 | -41.517 | d17 | air |  |
| 18 | infinity | 11.32 | air | stop |
| 19 | infinity | 15 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 27.859 | 2.49 | 1.53775 / 74.7 | element 10 |
| 22 | -38.892 | 0.1 | air |  |
| 23 | 25.863 | 2.81 | 1.43875 / 94.7 | element 11 |
| 24 | -27.911 | 1.03 | 1.85478 / 24.8 | element 12 |
| 25 | 771.99 | d25 | air |  |
| 26 | 38.655 | 2.8 | 1.74 / 28.3 | element 13 |
| 27 | -19.882 | 0.82 | 1.70154 / 41.2 | element 14 |
| 28 | 13.777 | 3.68 | air |  |
| 29 | -20.635 | 0.78 | 1.6968 / 55.5 | element 15 |
| 30 | -69.361 | d30 | air |  |
| 31 | 40.925 | 0.78 | 1.9165 / 31.6 | element 16 |
| 32 | 38.915 | 1.54 | 1.7936 / 37.1 | element 17 |
| 33 | -134.889 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 26.18 | mm | 0.105 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.9 deg, position 1 | 8.75 | mm | 0.175 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 41.37 | mm | 0.165 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.45 | mm | 0.102 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.94 deg, position 2 | 8.75 | mm | 0.175 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 80 | mm | 0.32 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 27.41 | mm | 0.11 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.24 deg, position 3 | 8.75 | mm | 0.175 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 8.50575), `ih_3` (calculated 8.92658): the printed height
  is that without distortion.
